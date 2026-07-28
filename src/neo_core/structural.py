from __future__ import annotations

from .models import CitySpec, StructuralAnalysis, StructuralCaseResult


def analyze_structure(city: CitySpec) -> StructuralAnalysis:
    import openseespy.opensees as ops

    skeleton = city.structural_skeleton
    node_tags = {node.id: index + 1 for index, node in enumerate(skeleton.nodes)}
    element_tags = {
        element.id: index + 1 for index, element in enumerate(skeleton.elements)
    }
    sector_ids = {sector.id for sector in city.sectors}
    cases: list[StructuralCaseResult] = []

    for load_case in skeleton.load_cases:
        ops.wipe()
        ops.model("basic", "-ndm", 2, "-ndf", 3)
        for node in skeleton.nodes:
            tag = node_tags[node.id]
            ops.node(tag, node.x, node.y)
            if any(node.fixed):
                ops.fix(tag, *(int(value) for value in node.fixed))

        ops.geomTransf("Linear", 1)
        effective_capacities: dict[str, float] = {}
        for element in skeleton.elements:
            particle_multiplier = 1 + 4 * load_case.particle_availability
            effective_modulus = (
                element.elastic_modulus
                * particle_multiplier
                * load_case.damage_modifier
            )
            effective_capacities[element.id] = (
                element.capacity
                * particle_multiplier
                * load_case.damage_modifier
            )
            tag = element_tags[element.id]
            if element.kind == "truss":
                ops.uniaxialMaterial("Elastic", tag, effective_modulus)
                ops.element(
                    "Truss",
                    tag,
                    node_tags[element.node_i],
                    node_tags[element.node_j],
                    element.area,
                    tag,
                )
            else:
                ops.element(
                    "elasticBeamColumn",
                    tag,
                    node_tags[element.node_i],
                    node_tags[element.node_j],
                    element.area,
                    effective_modulus,
                    element.moment_of_inertia,
                    1,
                )

        ops.timeSeries("Linear", 1)
        ops.pattern("Plain", 1, 1)
        for node_id in sector_ids:
            ops.load(node_tags[node_id], 0, -load_case.nodal_load, 0)
        ops.system("BandGeneral")
        ops.numberer("RCM")
        ops.constraints("Plain")
        ops.integrator("LoadControl", 1)
        ops.algorithm("Linear")
        ops.analysis("Static")
        result = ops.analyze(1)
        ops.reactions()

        unstable = [] if result == 0 else ["linear_static_analysis_failed"]
        displacements = {
            node.id: list(ops.nodeDisp(node_tags[node.id]))
            for node in skeleton.nodes
        }
        forces = {
            element.id: list(ops.eleForce(element_tags[element.id]))
            for element in skeleton.elements
        }
        reactions = {
            node.id: list(ops.nodeReaction(node_tags[node.id]))
            for node in skeleton.nodes
            if any(node.fixed)
        }
        utilization = {
            element.id: max(abs(value) for value in forces[element.id])
            / effective_capacities[element.id]
            for element in skeleton.elements
        }
        failed = [
            element_id
            for element_id, ratio in utilization.items()
            if ratio > 1
        ]
        recommendations = [
            f"repair or reinforce {element_id}"
            for element_id in failed
        ]
        if load_case.particle_availability < 0.5:
            recommendations.append("restore Particle structural binding")

        cases.append(
            StructuralCaseResult(
                case_name=load_case.name,
                node_displacements=displacements,
                element_forces=forces,
                support_reactions=reactions,
                utilization_ratios=utilization,
                failed_elements=failed,
                unstable_modes=unstable,
                particle_dependencies=[
                    element.id
                    for element in skeleton.elements
                    if element.particle_dependency
                ],
                repair_recommendations=recommendations,
            )
        )
    ops.wipe()
    return StructuralAnalysis(
        engine="OpenSeesPy",
        engine_version=ops.version(),
        cases=cases,
    )
