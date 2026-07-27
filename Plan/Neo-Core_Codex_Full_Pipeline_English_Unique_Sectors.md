# NEO-CORE — CODEX MASTER IMPLEMENTATION SPECIFICATION
## Ollama Planning Brain → Engineering Validation → Procedural 3D City → Walkable Unity Build

> Primary instruction for Codex. Ollama proposes designs. Deterministic solvers decide whether they are valid. Structured data, graphs, identity fingerprints, and solver reports are the source of truth.

---

# 1. Project Goal

Build a pipeline that converts a design prompt into:

1. A structured city specification.
2. Traceable structural, torque, particle, dependency, and identity graphs.
3. Constraint validation.
4. OpenSeesPy structural analysis.
5. PyChrono mechanism analysis.
6. Failure simulation and repair loops.
7. Parametric geometry.
8. A Blender scene and GLB export.
9. A Unity scene with colliders, NavMesh, movement, inspection, and runtime damage states.
10. A walkable 3D city prototype.

Example prompt:

```text
Generate a Ring 4 prototype district.
- 8 sectors
- 2 radial spines
- total torque <= 600
- one transfer tower
- one moving bridge
- one emergency extraction
- all objects traceable to CORE-001
- every critical object has at least two failure modes
- every sector and quarter must have a unique identity
```

Pipeline:

```text
Prompt
→ Ollama Planner
→ Structured Specification
→ Ring / Spine / Clock Cell Generation
→ Identity Generation
→ Graph Solvers
→ Constraint Solvers
→ OpenSeesPy
→ PyChrono
→ Failure Simulation
→ Repair Loop
→ Geometry Specification
→ Blender
→ GLB
→ Unity
→ Walkable Build
```

---

# 2. Fictional Physics Rule

The city may use imaginary materials and Torque Particles. The target is:

```text
Physically coherent within declared fictional physics.
```

Allowed Particle effects:

- Torque amplification
- Inertial suspension
- Structural binding
- Mass offset
- Friction suppression
- Magnetic suspension
- Chrono locking
- Temporary force storage
- Local time stabilization

Every effect must define:

```text
source
transmission path
junction
receiver
load
capacity
dependency
failure state
repair access
```

Nothing may float, rotate, lock, or remain stable without a declared cause.

---

# 3. Tool Responsibilities

## Ollama

Ollama may:

- Parse requirements.
- Generate design candidates.
- Select district patterns and imaginary materials.
- Generate sector and quarter identities.
- Read solver errors.
- Propose repairs.
- Return schema-compliant JSON.

Ollama may not:

- Approve its own design.
- Hide solver errors.
- Create untraceable objects.
- Treat invented capacities as validated.
- Generate final geometry before validation.

## NetworkX and Custom Solvers

Use for:

- Connectivity
- Torque flow
- Particle flow
- Dependencies
- Traceability
- Route availability
- Single points of failure
- Sector detachment
- Runtime failure propagation

## Z3 or OR-Tools

Use for:

- Hard constraints
- District placement
- Hazard separation
- Movement scheduling
- Collision avoidance
- Backup route rules
- Repair selection

## OpenSeesPy

Use for structural skeletons:

- Nodes
- Beams
- Columns
- Trusses
- Supports
- Joints
- Ring platforms
- Bridges
- Transfer towers
- Wall frames

Required cases:

```text
self-weight
occupancy and cargo
ring acceleration
ring stop and lock impact
storm lateral load
moving bridge operation
one-support loss
50% particle support
0% particle support
progressive failure candidate
```

## PyChrono

Use for moving mechanisms:

- Gears
- Shafts
- Bearings
- Clutches
- Counterweights
- Elevators
- Moving bridges
- Wall plate carriages
- Transfer towers
- Ring locks

## Blender

Use for parametric mesh generation, modular composition, collider proxies, LOD, metadata, and GLB export.

## Unity

Use for runtime movement, colliders, NavMesh, interactive mechanisms, trace inspection, and reduced-order damage states. Do not run full OpenSeesPy or PyChrono every frame.

---

# 4. Master City Topology

```text
CORE-001
    ↓
12 Primary Radial Spines
    ↓
Concentric Ring Drives
    ↓
Clock Cells
    ↓
Sectors
    ↓
Buildings / Machines / Bridges / Wall Plates
```

| Ring | Name | Count | Rotation | Function |
|---|---|---:|---|---|
| 1 | The Central | 1 core zone | fixed | Eternal Mechanism and central control |
| 2 | The Ring / Inner Core | 12 | clockwise | rulers, academies, ministries |
| 3 | The Patrician Dial | 24 | clockwise | elite luxury and entertainment |
| 4 | The Bourgeois Axle | 48 | counter-clockwise | commerce, guilds, middle class |
| 5 | The Industrial Gear | 96 | clockwise | heavy industry and logistics |
| 6 | The Rusting Rim | 192 | counter-clockwise | labor, slums, production, severance |
| 7 | The Wall | 768 plates | local rotation | storm armor |

Spine allocation:

```text
Ring 2:  1 sector per spine
Ring 3:  2 sectors per spine
Ring 4:  4 sectors per spine
Ring 5:  8 sectors per spine
Ring 6: 16 sectors per spine
Wall:   64 plates per spine
```

Every sector requires:

- One primary spine.
- At least one torque path.
- At least one Particle path.
- At least one structural path.
- At least one maintenance route.
- At least one public or gameplay route.
- At least one failure state.

---

# 5. Clock Cell Standard

Every sector must contain one or more Clock Cells.

```text
structural platform
torque input
torque output
torque junction
particle input
particle output
particle junction
locking clutch
maintenance route
public route
emergency route
damage boundary
dependency list
construction sequence
repair clearance
```

A sector containing only geometry is invalid.

---

# 6. District Distribution Rules

## Ring 2

| Sector | District |
|---:|---|
| 12 | Gateway Academy |
| 1 | Ancestral Courts |
| 2 | Cathedral of the Cog |
| 3 | Torque Ministry |
| 4 | High Judicature |
| 5 | Ancestral Courts |
| 6 | Noble Blood Academy |
| 7 | Conservatory of Time |
| 8 | Senate Circle |
| 9 | Chrono-Treasury |
| 10 | High Judicature |
| 11 | Ancestral Courts |

Repeated district families must still use distinct layouts, histories, traversal patterns, landmarks, security, and failure behavior.

## Ring 3

Repeat every four sectors:

```text
1 Art and performance
2 Fashion and mechanical jewelry
3 Embassy and private vaults
4 Casino and vice
```

Each four-sector group is a Patrician Quartet.

## Ring 4

Every four-sector quarter must contain:

```text
Machinist Guild
Press Ring
Brass Bazaar
Citizen Slumber
```

## Ring 5

District types:

```text
Foundry
Automata Factory
Siphon Station
Heavy Dock
```

Rules:

- Each type appears 24 times.
- The same hazardous type may not appear more than twice consecutively.
- Isolation cells separate high-risk systems.
- Particle-heavy groups require drains.
- Explosive groups require blast separation.
- Each industrial quarter must have a distinct production chain.

## Ring 6

District types:

```text
Agrarian Grid
Scrap Heaps
Sludge Vaults
Severance Fuses
```

Every four-sector group must contain all four.

Every Severance Fuse sector requires:

- Severance boundary
- Emergency flywheel
- Manual survival route
- Maintenance route
- Outlands exit or escape route
- Population consequence
- Inner-city torque consequence

## The Wall

Plate types:

```text
Bastion Plate
Vent Shingle
Magnetic Grate
```

Every wall plate requires:

```text
rotation carriage
locking arm
counterweight
particle actuator
inner service route
storm load rating
damage profile
trace path to spine
```

Adjacent plate groups may not repeat the exact same sequence.

---

# 7. Mandatory Unique Sector and Quarter Identity System

No two sectors may be functionally and visually identical.

No two quarters or quartets may be identical except for a simple rotation, mirror, or asset swap.

## 7.1 Sector Identity Fields

Every sector must define:

```text
identity_id
identity_name
district_family
cultural_theme
historical_origin
dominant_profession
social_class
architectural_language
primary_landmark
secondary_landmark
street_topology
vertical_profile
mechanical_signature
particle_signature
lighting_signature
sound_signature
weather_exposure
local_hazard
security_style
public_activity
black_market_activity
daily_schedule
movement_phase_behavior
primary_gameplay_route
secondary_gameplay_route
parkour_signature
combat_signature
stealth_signature
loot_signature
failure_signature
repair_signature
narrative_hook
faction_presence
color_material_palette
silhouette_profile
```

## 7.2 Required Difference

Each neighboring sector must differ in at least five dimensions.

Each sector inside the same quarter must differ in at least eight dimensions.

Each quarter must differ from every other quarter in at least ten dimensions.

Difference dimensions:

1. District function
2. Landmark type
3. Street topology
4. Vertical profile
5. Mechanical motion
6. Torque behavior
7. Particle behavior
8. Traversal pattern
9. Combat geometry
10. Stealth geometry
11. Security style
12. Hazard
13. Soundscape
14. Lighting
15. Material palette
16. Social activity
17. Historical story
18. Failure behavior
19. Loot profile
20. Movement-window opportunity

## 7.3 Identity Fingerprint

```json
{
  "sector_id": "R4-S017",
  "identity_fingerprint": {
    "district_family": "press_ring",
    "topology": "radial_alley_spiral",
    "vertical_profile": "terraced_midrise",
    "landmark": "rotating_print_cylinder",
    "mechanical_signature": "reciprocating_press_shafts",
    "particle_signature": "low_particle_noise",
    "hazard": "paper_dust_ignition",
    "security": "civil_patrol_and_censors",
    "traversal": "roofline_to_press_belts",
    "failure": "ink_pump_flood_and_belt_jam"
  }
}
```

## 7.4 Similarity Validator

Implement:

- Weighted Jaccard similarity
- Categorical distance
- Tag-set similarity
- Street-graph comparison
- Traversal-graph comparison
- Landmark comparison
- Layout-shape comparison

Default limits:

```text
neighbor similarity < 0.65
same-quarter similarity < 0.55
city-wide duplicate similarity < 0.80
```

Error code:

```text
SECTOR_IDENTITY_TOO_SIMILAR
```

Repair options:

```text
change_landmark
change_street_topology
change_vertical_profile
change_mechanical_signature
change_particle_signature
change_hazard
change_security_style
change_gameplay_route
change_failure_signature
change_cultural_theme
```

## 7.5 Anti-Copy Rules

Allowed:

- Reusing a modular wall kit
- Reusing windows or structural modules
- Reusing a gear station family

Not allowed:

- Same building arrangement
- Same landmark placement
- Same street graph
- Same traversal graph
- Same failure sequence
- Same lighting and sound combination
- A mirrored or rotated duplicate presented as a new sector

## 7.6 Seeded Identity

Identity must be deterministic from:

```text
city_seed
ring_id
sector_id
quarter_id
identity_seed
```

The same seed reproduces the same city. A new seed changes identities without violating district rules.

## 7.7 Landmark Rules

Every sector needs one primary landmark.

Every quarter needs one quarter-scale landmark that connects or visually organizes all four sectors.

Examples:

```text
Patrician Quartet:
a four-stage opera mechanism that aligns once per day

Bourgeois Quarter:
a shared transfer tower for workers and cargo

Industrial Quarter:
a segmented production machine spanning four sectors

Rusting Rim Quarter:
a failing communal flywheel used by four neighborhoods
```

## 7.8 Mechanical Signature

Every sector needs one locally unique mechanical behavior, such as:

```text
oscillating floors
telescoping streets
rotating courtyards
counterweighted towers
walking cranes
sliding facade plates
clock-hand bridges
retractable market lanes
inverted elevators
gear-driven canal gates
```

## 7.9 Failure Signature

Every sector needs a distinct failure pattern, such as:

```text
partial tilt without collapse
torque starvation
particle-field decay
bridge misalignment
pressure vent rupture
gear tooth cascade
magnetic plate lock
counterweight runaway
local time desynchronization
severance fuse activation
```

Failures must change traversal and dependencies differently.

---

# 8. Quarter Generation Workflow

For each four-sector quarter or quartet:

```text
1. Select required district categories.
2. Generate one shared quarter theme.
3. Generate one quarter-scale landmark.
4. Generate four distinct sector identities.
5. Generate four local landmarks.
6. Generate a shared torque concept.
7. Generate a shared particle concept.
8. Generate distinct public, maintenance, and emergency routes.
9. Generate one shared social conflict.
10. Generate distinct narrative hooks.
11. Generate distinct failure signatures.
12. Validate similarity.
13. Repair duplicates.
```

Quarter schema:

```json
{
  "quarter_id": "R4-Q05",
  "name": "The Ink and Brass Quarter",
  "shared_theme": "independent publishing and covert engineering",
  "shared_landmark": "The Twelve-Drum Printing Tower",
  "shared_conflict": "censorship versus underground publication",
  "shared_torque_concept": "intermittent press-cycle torque",
  "shared_particle_concept": "low-output particle masking",
  "sector_ids": ["R4-S017", "R4-S018", "R4-S019", "R4-S020"],
  "identity_similarity_limit": 0.55
}
```

---

# 9. Time and Movement

Example transition:

```text
09:40 Great Chime warning
09:40–09:50 bridges retract and locks release
09:50–10:10 ring movement
10:10 new position locks
```

Default offsets:

| Ring | Schedule |
|---|---|
| Ring 2 | every two hours |
| Ring 3 | hourly near minute 50 |
| Ring 4 | hourly near minute 05 |
| Ring 5 | hourly near minute 20 |
| Ring 6 | hourly near minute 35 |
| Wall | every 15 minutes, sector-dependent |

Every sector identity must define:

- Normal behavior
- Warning behavior
- Movement behavior
- Locking behavior
- Post-movement route changes
- Security changes
- Civilian behavior
- Runner opportunities

Movement behavior contributes to uniqueness.

---

# 10. Required Graphs

## Structural Graph

Tracks support, load path, stability, connections, and progressive failure.

## Mechanical Graph

Tracks torque sources, shafts, gearboxes, clutches, flywheels, receivers, and backups.

## Particle Graph

Tracks Particle sources, conduits, amplifiers, junctions, receivers, and loss states.

## Dependency Graph

Tracks requirements, disabled systems, routes, extraction, emergency activation, and civilian consequences.

## Identity Graph

Tracks themes, landmarks, topology, traversal, visual repetition, gameplay repetition, and narrative repetition.

---

# 11. Damage Model

Do not use hit points as the only failure condition.

Damage event:

```text
damage_type
impact_energy
impulse
direction
contact_area
duration
frequency
temperature
particle_interference
hit_position
target_component
```

Minimum types:

```text
Impact
Compression
Tension
Shear
Torsion
Bending
Abrasion
Vibration
Heat
Magnetic Disruption
Particle Disruption
Chrono Disruption
```

Failure flow:

```text
Damage Event
→ Material Response
→ Connection Response
→ Capacity Reduction
→ Graph Updates
→ Load Redistribution
→ Secondary Failure Check
→ Runtime State
```

---

# 12. Imaginary Materials

```json
{
  "material_id": "MAT-AETHER-BRASS",
  "name": "Aether Brass",
  "base": {
    "density": 7800,
    "elastic_stiffness": 1.0,
    "compression_capacity": 1.2,
    "tension_capacity": 0.8,
    "shear_capacity": 0.7,
    "torsion_capacity": 0.9,
    "bending_capacity": 0.75,
    "impact_resistance": 0.65,
    "abrasion_resistance": 0.55,
    "heat_resistance": 0.7
  },
  "particle": {
    "affinity": 0.95,
    "structural_binding_multiplier": 5.0,
    "mass_offset_factor": 0.2,
    "chrono_stability": 0.7,
    "magnetic_response": 0.8,
    "friction_suppression": 0.9
  },
  "failure_modes": [
    "particle_delamination",
    "torsion_fracture",
    "chrono_desynchronization"
  ]
}
```

```text
Effective Capacity =
Base Capacity
× Particle Enhancement
× Current Particle Availability
× Damage State Modifier
```

Analyze:

- Base case
- Particle-enhanced case
- Partial Particle loss
- Complete Particle loss
- Transitional failure

---

# 13. Ollama Planning Loop

Ollama receives:

- World rules
- Ring rules
- District rules
- Sector uniqueness rules
- Quarter uniqueness rules
- Material library
- Allowed components
- Schemas
- Solver errors
- Current run context

Planning output must be JSON only.

Retry invalid JSON up to three times, then use a deterministic fallback.

Repair order:

```text
1 Connectivity
2 Collision
3 Structural stability
4 Torque capacity
5 Particle capacity
6 Backup routes
7 Movement schedule
8 Identity duplication
9 Gameplay routes
10 Visual preference
```

---

# 14. OpenSeesPy Integration

Map:

```text
structural nodes → OpenSees nodes
beams and columns → beam-column elements
cables and ties → truss elements
supports → fixities
connections → constraints or springs
imaginary materials → normalized equivalent properties
```

Particle effects become equivalent effects:

```text
Mass Offset → reduced effective mass
Structural Binding → increased connection stiffness and capacity
Inertial Suspension → reduced acceleration load
Chrono Lock → temporary restraint
```

Required outputs:

```text
node_displacements
element_forces
support_reactions
utilization_ratios
failed_elements
unstable_modes
particle_dependencies
repair_recommendations
```

---

# 15. PyChrono Integration

Use for:

```text
moving bridges
transfer towers
ring locks
clutches
gearboxes
counterweights
elevators
wall plate carriages
```

Bake results into:

```text
animation curves
state-machine thresholds
torque requirements
jam thresholds
break thresholds
collision envelopes
```

---

# 16. Parametric Geometry and Blender

Geometry may be generated only after validation.

Every sector requires:

```text
main walkable route
maintenance route
emergency route
torque room
particle junction
vertical circulation
primary landmark
unique traversal feature
unique failure visualization
```

Blender inputs:

```text
geometry_spec.json
material_library.json
runtime_damage_model.json
movement_schedule.json
sector_identity.json
quarter_identity.json
```

Blender tasks:

```text
create ring / quarter / sector collections
generate unique street graphs
place identity-driven modular buildings
generate landmarks
generate bridges and mechanisms
generate particle conduits
create walkable surfaces
create collider proxies
assign identity palettes
add metadata
generate LOD
save .blend
export .glb
export Unity manifest
```

Object names:

```text
R4_Q05_S017_BUILDING_001
R4_Q05_S017_LANDMARK_001
R4_Q05_S017_COLLIDER_001
R4_Q05_S017_SHAFT_001
```

---

# 17. Unity Pipeline

Create an Editor command:

```text
NeoCore > Import Generated City
```

The importer must:

- Read the scene manifest.
- Import GLB.
- Create prefabs.
- Map materials.
- Create colliders.
- Attach runtime components.
- Place spawn points.
- Bake NavMesh.
- Save the scene.

Runtime components:

```text
NeoCityObject
SectorIdentity
QuarterIdentity
TorqueReceiver
ParticleReceiver
DamageReceiver
StructuralState
DependencyController
MovingMechanism
TraceViewer
SectorController
RingController
```

Walkable prototype:

```text
walk
run
jump
stairs
ramps
doors
moving bridge
elevator
trace UI
sector identity UI
damage test console
```

---

# 18. Validation Checklist

Engineering:

```text
[ ] Every sector connects to a spine.
[ ] Every spine connects to CORE-001.
[ ] Every building connects to a Clock Cell.
[ ] Every Clock Cell has torque input.
[ ] Every Particle receiver has a Particle path.
[ ] Every critical system has a backup route.
[ ] No edge exceeds capacity.
[ ] No ring exceeds torque budget.
[ ] Movement schedules do not cause invalid collisions.
[ ] Every detachable sector has a severance boundary.
[ ] Every critical object has failure modes.
[ ] Damage updates graph states.
[ ] Critical components have repair access.
[ ] One failure does not remove every gameplay route.
[ ] At least one extraction or emergency state remains.
```

Identity:

```text
[ ] Every sector has a complete identity profile.
[ ] Every quarter has a shared identity.
[ ] Every sector has one primary landmark.
[ ] Every quarter has one quarter-scale landmark.
[ ] Neighbor similarity is below 0.65.
[ ] Same-quarter similarity is below 0.55.
[ ] City-wide duplicate similarity is below 0.80.
[ ] No sector is only a rotated or mirrored duplicate.
[ ] Every sector has a unique traversal signature.
[ ] Every sector has a unique failure signature.
[ ] Every sector has a unique sound and lighting combination.
[ ] Every quarter has a unique social conflict.
```

---

# 19. Repository Structure

```text
neo-core-city-generator/
├── README.md
├── AGENTS.md
├── pyproject.toml
├── config/
├── docs/
├── assets/
├── src/neo_core/
│   ├── cli.py
│   ├── pipeline.py
│   ├── ollama/
│   ├── schemas/
│   ├── planning/
│   ├── identity/
│   │   ├── generator.py
│   │   ├── fingerprint.py
│   │   ├── similarity.py
│   │   ├── validator.py
│   │   └── repair.py
│   ├── graphs/
│   ├── solvers/
│   ├── opensees/
│   ├── chrono/
│   ├── repair/
│   ├── geometry/
│   ├── blender/
│   └── runtime_baker/
├── blender/
├── unity/
├── data/
│   ├── rules/
│   ├── imaginary_materials/
│   ├── identity_templates/
│   ├── cultural_themes/
│   ├── landmark_templates/
│   └── seeds/
├── outputs/
└── tests/
```

---

# 20. Roadmap

## Phase 0 — Bootstrap

Repository, schemas, units, IDs, configuration, CLI, Ollama health check, adapter interfaces, tests.

## Phase 1 — Structured Planner

Ollama JSON output, retries, requirement parser, city specification.

## Phase 2 — Rings, Spines, and Clock Cells

Deterministic topology and traceability.

## Phase 3 — Sector and Quarter Identity

Identity schemas, fingerprints, similarity validation, deterministic repairs, and Ollama repairs.

Exit criteria:

```text
8 prototype sectors
2 quarters
no duplicate identities
same seed reproduces output
different seed changes identities without violating district rules
```

## Phase 4 — Torque and Particle Graphs

Flow, capacity, backup, dependencies.

## Phase 5 — Constraints and Schedules

Placement, movement offsets, bridge windows, collision, and identity-aware movement behavior.

## Phase 6 — OpenSeesPy

Structural skeleton, load cases, Particle support cases, repair recommendations.

## Phase 7 — PyChrono

Moving bridge, clutch, shaft, counterweight, emergency states.

## Phase 8 — Failure and Repair

Scenario generation, propagation, repairs, logs.

## Phase 9 — Geometry Specification

Unique street graphs, landmarks, routes, collider proxies, LOD.

## Phase 10 — Blender

Headless generation, identity-driven geometry, materials, metadata, GLB.

## Phase 11 — Unity Walkable Prototype

Importer, colliders, NavMesh, controller, mechanisms, trace UI, identity UI.

## Phase 12 — Runtime Damage

State transitions, route changes, dependency updates, unique failure visuals.

## Phase 13 — Full Prototype District

```text
8 sectors
2 quarters
2 spines
20–40 buildings
2 moving mechanisms
1 extraction
1 emergency route
unique identities
```

---

# 21. First Codex Task

```text
TASK: Bootstrap Neo-Core City Generator Phases 0–3.

Create:
- Python project
- Pydantic schemas
- configuration system
- Ollama client interface with mock implementation
- Ring, Spine, and Clock Cell generator
- sector identity schema
- quarter identity schema
- deterministic identity generator
- identity fingerprint generator
- weighted similarity validator
- NetworkX traceability validator
- CLI commands: doctor, plan, validate, validate-identity
- unit tests and golden tests

Prototype:
- CORE-001
- SPINE-01 and SPINE-02
- 8 sectors
- 2 quarters
- deterministic seed 42
- all sectors must have distinct identities
- no sector may be a rotated or mirrored duplicate

Do not integrate Blender, Unity, OpenSeesPy, or PyChrono yet.
Create adapter interfaces and health-check stubs only.

Definition of Done:
- pytest passes
- neo-core doctor runs
- neo-core plan --mock creates valid JSON
- every sector traces to CORE-001
- disconnected sectors are rejected
- identity thresholds are enforced
- duplicate sectors are rejected
- seed 42 reproduces golden output
- README contains setup and commands
```

---

# 22. Final Principle

```text
World Rules
→ Ollama Candidate
→ Structured Data
→ Unique Sector Identities
→ Traceable Graphs
→ Deterministic Solvers
→ OpenSeesPy
→ PyChrono
→ Failure and Repair
→ Parametric Geometry
→ Blender
→ Unity
→ Walkable Runtime
```

Source of truth:

```text
JSON
Graphs
Identity fingerprints
Solver reports
Repair logs
```

Every object must define:

```text
location
identity
purpose
source
path
capacity
dependency
failure
repair access
gameplay effect
difference from similar objects
```

If any required field is missing, the object is incomplete.
