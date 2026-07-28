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

---

# 28. UNITY MULTI-SCENE ARCHITECTURE — ONE SECTOR PER SCENE

This section overrides any earlier assumption that a generated district is imported into one monolithic Unity scene.

The generated city must use:

```text
One Unity scene per sector.
```

A Quarter, Quartet, Ring, district, or full city is assembled at runtime by loading multiple sector scenes additively. The sector scene is the smallest independently streamable world unit.

## 28.1 Scene Layers

```text
Bootstrap Scene
    ↓
Persistent Systems Scene
    ↓
World Coordination Scene
    ↓
Sector Scenes loaded additively
    ↓
Optional Interior / Hero / Event Scenes
```

### Bootstrap Scene

Example: `SCN_Bootstrap`

Responsibilities:

- start the application
- load configuration and save data
- initialize networking
- initialize scene streaming
- load the Persistent Systems Scene
- load the selected World Coordination Scene
- request the initial sector set

The Bootstrap Scene must contain no permanent city geometry.

### Persistent Systems Scene

Example: `SCN_PersistentSystems`

Contains:

- GameSession
- NetworkManager
- SaveSystem
- AudioManager
- InputManager
- UI root
- Player spawning service
- Inventory and quest services
- Runtime damage authority
- Torque and Particle simulation coordinators
- Global time and ring movement controller
- Scene streaming service
- Cross-sector dependency service
- Object registry
- World-state cache

Do not duplicate these systems inside sector scenes.

### World Coordination Scene

Examples:

```text
SCN_World_GrandDrive
SCN_World_Outlands
SCN_World_NeoCore
```

Contains only lightweight global world data:

- ring definitions
- radial spine definitions
- sky, weather, fog, and directional light
- global storm controller
- global ring schedule
- sector adjacency graph
- sector loading volumes
- world origin settings
- shared cinematic anchors
- global audio zones
- cross-sector route definitions

It must not contain detailed sector buildings.

### Sector Scene

Naming:

```text
SCN_R{ring}_Q{quarter}_S{sector}_{slug}
```

Examples:

```text
SCN_R4_Q05_S017_InkGear
SCN_R4_Q05_S018_CopperForum
SCN_R5_Q02_S011_EmberFoundry
SCN_R6_Q12_S046_BlindFuse
```

Each sector scene contains only assets owned by that sector.

### Optional Interior Scene

Naming: `SCN_INT_R4_S017_PrintingTower`

Use for large dungeons, boss interiors, academies, vaults, hero landmarks, and underground gear chambers.

### Optional Event Scene

Naming: `SCN_EVT_R5_S011_FoundryCollapse`

Use for temporary destruction states, public events, bosses, cinematics, and major severance events.

## 28.2 Sector Scene Ownership

A sector scene must own:

- sector platform or terrain
- buildings, roads, and landmarks
- local shafts and Particle conduits
- local bridges and moving mechanisms
- gameplay routes and hazards
- AI and loot spawn points
- extraction points
- local audio and lighting
- reflection probes
- local damage objects
- local NavMesh data
- sector boundary portals

A sector scene must not own global time, global weather, the save database, global UI, the network manager, full-ring simulation, or cross-sector authoritative state.

## 28.3 Required Sector Root

```text
SCN_R4_Q05_S017_InkGear
├── __SECTOR_ROOT__
│   ├── Metadata
│   ├── Geometry
│   │   ├── Structural
│   │   ├── Architecture
│   │   ├── Roads
│   │   ├── Landmarks
│   │   └── Background
│   ├── Mechanical
│   │   ├── Shafts
│   │   ├── Gears
│   │   ├── Clutches
│   │   ├── Bridges
│   │   └── ParticleConduits
│   ├── Gameplay
│   │   ├── Routes
│   │   ├── Interactions
│   │   ├── SpawnPoints
│   │   ├── Loot
│   │   ├── AI
│   │   ├── Extraction
│   │   └── Hazards
│   ├── Navigation
│   │   ├── NavMeshSurface
│   │   ├── NavMeshLinks
│   │   └── OffMeshLinks
│   ├── Lighting
│   ├── Audio
│   ├── VFX
│   ├── Streaming
│   │   ├── SectorPortals
│   │   ├── LoadVolumes
│   │   └── NeighborAnchors
│   └── Debug
```

The importer must create missing roots automatically.

## 28.4 Sector Scene Manifest

Each sector exports a separate manifest such as `sector_R4_Q05_S017_manifest.json`.

```json
{
  "scene_id": "SCN_R4_Q05_S017_InkGear",
  "sector_id": "R4-S017",
  "quarter_id": "R4-Q05",
  "ring_id": "R4",
  "spine_ids": ["SPINE-05"],
  "scene_path": "Assets/NeoCore/Generated/Scenes/R4/Q05/SCN_R4_Q05_S017_InkGear.unity",
  "geometry_glb": "Assets/NeoCore/Generated/Models/R4/Q05/R4_S017.glb",
  "runtime_data": "Assets/NeoCore/Generated/Data/R4/Q05/R4_S017_Runtime.asset",
  "identity_data": "Assets/NeoCore/Generated/Data/R4/Q05/R4_S017_Identity.asset",
  "neighbors": [],
  "interior_scenes": [],
  "event_scenes": [],
  "navmesh_asset": "Assets/NeoCore/Generated/NavMesh/R4/Q05/R4_S017_NavMesh.asset",
  "lighting_profile": "LIGHT_R4_Q05_S017",
  "audio_profile": "AUDIO_R4_Q05_S017",
  "estimated_memory_mb": 280,
  "streaming_radius": 1,
  "preload_neighbors": true,
  "checksum": ""
}
```

## 28.5 World Manifest

Create `grand_drive_world_manifest.json`.

```json
{
  "world_id": "grand_drive",
  "bootstrap_scene": "SCN_Bootstrap",
  "persistent_scene": "SCN_PersistentSystems",
  "coordination_scene": "SCN_World_GrandDrive",
  "initial_sector_id": "R6-S046",
  "rings": [],
  "sector_manifests": [],
  "world_origin_mode": "floating_origin",
  "maximum_loaded_sector_scenes": 9
}
```

The world manifest is the runtime entry point for city streaming.

## 28.6 Additive Loading Rules

Required operations:

```text
Load sector scene additively
Activate sector scene
Register sector objects
Connect cross-sector portals
Restore sector runtime state
Enable AI and gameplay
Cache sector state before unload
Unload distant sector scene
```

Recommended loaded set:

- current sector
- clockwise neighbor
- counter-clockwise neighbor
- inner radial neighbor
- outer radial neighbor
- any destination of a visible bridge
- any active event scene
- any sector containing a squad member

The prototype should keep three to nine sector scenes loaded. Never load the entire city.

## 28.7 Sector Scene Streaming Service

Create `SectorSceneStreamingService`.

Responsibilities:

- track player and squad sectors
- determine required neighbors
- load and unload additive scenes
- delay unloading during traversal
- register and unregister scene objects
- restore runtime states
- preload bridge destinations
- coordinate network authority
- enforce memory limits
- expose debug data

Required API:

```csharp
Task LoadSectorAsync(string sectorId);
Task UnloadSectorAsync(string sectorId);
Task PreloadSectorAsync(string sectorId);
bool IsSectorLoaded(string sectorId);
IReadOnlyCollection<string> GetLoadedSectors();
void PinSector(string sectorId, string reason);
void UnpinSector(string sectorId, string reason);
```

## 28.8 Sector Boundary Portals

Every cross-sector connection requires a portal pair.

Fields:

```text
portal_id
owner_sector_id
target_sector_id
connection_id
entry_transform
exit_transform
required_target_scene
connection_type
movement_window
is_bidirectional
preload_distance
unload_delay
```

Portal flow:

1. Preload target sector.
2. Validate that the connection is active.
3. Register the target portal.
4. Transfer the player without a visible loading screen.
5. Keep the previous sector loaded until the unload buffer is cleared.

Supported types:

```text
Street Boundary
Scheduled Bridge
Transfer Tower
Maintenance Tunnel
Cargo Link
Runner Crossing
Elevator
Interior Entrance
Wall Gap
```

## 28.9 Cross-Sector Mechanisms

A bridge, shaft, train, or moving platform may span multiple scenes. Do not duplicate authoritative logic.

Use `CrossSectorMechanismController`.

One scene owns authority. Other scenes contain visual or docking proxies.

The shared record must contain:

```text
authority_sector_id
proxy_sector_ids
current_state
movement_schedule
torque_source
particle_source
damage_state
```

Pin the authority sector while the mechanism is active or visible.

## 28.10 Global Ring Movement

Do not rotate every full scene hierarchy around the world every frame during early development.

Use two layers:

### Logical Ring Coordinates

```text
ring_id
sector_index
ring_angle
clock_position
movement_phase
```

### Runtime Sector Transform

The World Coordination Scene computes current world transforms for loaded sectors.

Support two modes:

#### Preview Mode

- sector roots remain mostly stationary
- local bridges and boundaries demonstrate movement
- use for early development

#### Full Ring Mode

- loaded sector roots move according to ring transforms
- floating origin limits precision errors
- portals update dynamically
- player platform attachment preserves motion

Implement Full Ring Mode only after sector streaming is stable.

## 28.11 Floating Origin

Create `FloatingOriginService`.

Rules:

- keep active players near origin
- shift all loaded sector roots together
- preserve logical city coordinates separately
- preserve deterministic network coordinates
- do not save positions only as Unity world coordinates

Save format:

```json
{
  "sector_id": "R4-S017",
  "local_position": [14.2, 3.0, -8.4],
  "local_rotation": [0, 180, 0],
  "logical_ring_angle": 72.5
}
```

## 28.12 NavMesh Per Sector

Each sector scene owns local NavMesh data.

Requirements:

- independent NavMesh baking
- cross-sector NavMeshLink proxies
- links active only when both scenes are loaded
- broken routes disable links
- moving bridge links follow bridge state
- AI cannot enter unloaded sectors
- cross-sector AI requests trigger preload

Large interiors own separate NavMesh data.

## 28.13 Lighting Per Sector

Use:

```text
Global dynamic sun and sky
Sector-local baked or mixed lighting
Sector-local reflection probes
Sector-local light probes
```

Validate boundary seams for intensity, fog, reflections, shadows, and exposure.

## 28.14 Audio Per Sector

Every sector owns a unique audio profile:

- mechanical rhythm
- machinery ambience
- civilian activity
- storm leakage
- alarms
- movement warning
- failure sounds
- landmark audio

The global audio manager blends profiles across loaded sectors.

## 28.15 Save State Per Sector

Create `SectorRuntimeState`.

Store:

```text
sector_id
loaded_version
movement_phase
damage_states
destroyed_objects
looted_containers
opened_doors
disabled_devices
active_objectives
resolved_events
AI persistence data
extraction states
```

Before unload: serialize authoritative state. After load: register objects, apply saved state, restore dependencies, and rebuild navigation links.

## 28.16 Addressables

Use Unity Addressables.

Address patterns:

```text
scene/sector/R4/Q05/S017
scene/interior/R4/S017/printing_tower
data/sector/R4/Q05/S017
model/sector/R4/Q05/S017
```

Labels:

```text
ring_R4
quarter_R4_Q05
sector_R4_S017
generated
walkable
streamable
```

Registration must be automatic.

## 28.17 Multiplayer Authority

- server owns sector runtime state
- server decides simulated sectors
- clients may preload extra visuals
- destruction is server-authoritative
- cross-sector mechanisms have one owner
- sectors remain pinned while authoritative players or events exist
- squad members may occupy adjacent sectors

Sector states:

```text
Not Loaded
Client Visual Loaded
Server Simulated
```

## 28.18 Generated Unity Folder Structure

```text
Assets/NeoCore/
├── Core/
│   ├── Runtime/
│   ├── Editor/
│   └── Networking/
├── Generated/
│   ├── Scenes/
│   │   ├── Bootstrap/
│   │   ├── Persistent/
│   │   ├── Worlds/
│   │   ├── R2/
│   │   ├── R3/
│   │   ├── R4/
│   │   ├── R5/
│   │   ├── R6/
│   │   ├── Wall/
│   │   ├── Interiors/
│   │   └── Events/
│   ├── Models/
│   ├── Prefabs/
│   ├── Data/
│   ├── Materials/
│   ├── Lighting/
│   ├── Audio/
│   ├── NavMesh/
│   └── Manifests/
└── Templates/
```

## 28.19 Unity Editor Tools

Create:

```text
NeoCore > Import World Manifest
NeoCore > Generate Sector Scene
NeoCore > Rebuild Sector Scene
NeoCore > Validate Sector Scene
NeoCore > Validate Scene Boundaries
NeoCore > Bake Sector NavMesh
NeoCore > Register Addressables
NeoCore > Open Sector Browser
NeoCore > Run Streaming Preview
```

The Sector Browser must show identity, validation, memory estimate, neighbors, NavMesh, lighting, Addressables, checksum, and generation run.

## 28.20 Pipeline Changes

Required final Unity stage:

```text
Validated city data
→ Per-sector Geometry Specifications
→ Per-sector GLB files
→ Per-sector manifests
→ Per-sector Unity scenes
→ World manifest
→ Addressables registration
→ Additive streaming validation
→ Walkable multi-scene build
```

Required Python modules:

```text
src/neo_core/unity/
├── scene_partition.py
├── sector_manifest.py
├── world_manifest.py
├── portal_generator.py
├── addressables_manifest.py
├── scene_validation.py
└── streaming_budget.py
```

Required Unity runtime scripts:

```text
SectorSceneStreamingService.cs
SectorSceneHandle.cs
SectorPortal.cs
CrossSectorMechanismController.cs
WorldSectorGraph.cs
FloatingOriginService.cs
SectorRuntimeState.cs
SectorObjectRegistry.cs
```

Required editor scripts:

```text
WorldManifestImporter.cs
SectorSceneGenerator.cs
SectorSceneValidator.cs
SectorBoundaryValidator.cs
GeneratedAddressablesRegistrar.cs
SectorBrowserWindow.cs
```

## 28.21 Scene Partition Rules

1. Assign every generated object to one sector.
2. Split boundary-crossing objects or declare authority/proxy ownership.
3. Do not place one building across two sectors unless declared a cross-sector landmark.
4. Cross-sector landmarks require one authority scene and visual proxies.
5. Local colliders remain in the owner scene.
6. Cross-sector triggers use portal records.
7. Background silhouettes may be duplicated as non-interactive proxies.
8. Authoritative destructible geometry may not be duplicated.
9. Every sector scene must open independently in the Editor.
10. An isolated sector scene must show debug floor, spawn point, and boundary markers.

## 28.22 Streaming Budget

Each sector estimates:

```text
mesh memory
texture memory
audio memory
NavMesh memory
runtime object count
dynamic mechanism count
AI capacity
VFX capacity
```

Prototype targets:

```text
maximum loaded sector scenes: 5
target loaded memory: <= 2.5 GB
target active AI: <= 80
target dynamic mechanisms: <= 30
target runtime destructible objects: <= 300
```

If over budget, reduce LOD, delay preload, use proxies, unload unpinned sectors, or reduce AI activation.

## 28.23 Proxy Rendering

Each sector exports:

```text
sector_proxy_low.glb
sector_proxy_silhouette.glb
```

Proxies have no gameplay collision or authoritative destruction. They preserve silhouette identity and are replaced when the full scene loads.

## 28.24 Per-Sector Validation

```text
[ ] Scene opens without missing references.
[ ] Sector root exists.
[ ] Sector ID matches manifest.
[ ] Owned objects belong to the correct sector.
[ ] No duplicate authoritative cross-sector object exists.
[ ] Spawn point is valid.
[ ] Main, maintenance, and emergency routes exist.
[ ] Local NavMesh is valid.
[ ] Boundary portals reference valid neighbors.
[ ] Torque and Particle receivers register correctly.
[ ] Runtime damage objects have IDs.
[ ] Lighting and audio profiles are assigned.
[ ] Addressable entry exists.
[ ] Memory estimate is within budget.
```

## 28.25 Multi-Scene Validation

```text
[ ] Bootstrap loads Persistent Systems and World Coordination.
[ ] Initial sector loads.
[ ] Neighbor sectors preload.
[ ] Player crosses without a loading screen.
[ ] Previous sector unloads after the buffer.
[ ] Cross-sector bridge remains synchronized.
[ ] NavMesh links update correctly.
[ ] Sector state survives unload and reload.
[ ] Destroyed objects remain destroyed.
[ ] Floating origin preserves positions.
[ ] Squad members may occupy adjacent sectors.
[ ] No duplicate global systems appear.
[ ] Addressables build succeeds.
[ ] Windows build starts from Bootstrap.
```

## 28.26 Updated Unity MVP

```text
SCN_Bootstrap
SCN_PersistentSystems
SCN_World_Prototype
SCN_R4_Q01_S001
SCN_R4_Q01_S002
SCN_R4_Q01_S003
1 optional interior scene
```

Required behavior:

- start from Bootstrap
- load Persistent Systems
- load World Prototype
- load Sector 1
- preload Sector 2
- walk from Sector 1 to Sector 2
- unload Sector 1 after entering Sector 3
- preserve one damaged object state after reload
- use one cross-sector moving bridge
- use separate NavMesh data per sector
- display current sector ID in debug UI

## 28.27 New Implementation Phases

### Phase 11A — Per-Sector Unity Scene Generation

Deliverables:

```text
Scene partitioner
Per-sector GLB export
Per-sector manifest
Sector scene generator
World manifest
Bootstrap scene
Persistent Systems scene
World Coordination scene
Sector portal generation
Addressables registration
```

Exit criteria:

```text
three sector scenes load additively
player crosses two boundaries
no duplicate global managers
sector state persists after unload
```

### Phase 11B — Streaming and Cross-Sector Systems

Deliverables:

```text
SectorSceneStreamingService
FloatingOriginService
CrossSectorMechanismController
NavMesh portal links
Proxy sector rendering
memory budget enforcement
multiplayer-ready authority interface
```

Exit criteria:

```text
five-sector streaming test passes
moving bridge works across two scenes
sector unload does not break dependencies
debug streaming overlay works
```

## 28.28 Updated Codex Task

```text
TASK: Generate one Unity scene per sector.

Input:
- world manifest
- three validated sector manifests
- three sector GLB files
- runtime data
- identity data
- adjacency graph

Create:
- SCN_Bootstrap
- SCN_PersistentSystems
- SCN_World_Prototype
- one Unity scene per sector
- additive sector streaming service
- sector portals
- per-sector NavMesh
- Addressables entries
- runtime state persistence
- debug sector overlay

Definition of Done:
- Unity opens through SCN_Bootstrap
- initial sector loads additively
- adjacent sector preloads
- player crosses sectors without a loading screen
- old sector unloads safely
- damaged object state persists after reload
- all tests pass
```

## 28.29 Final Unity Principle

```text
One sector = one independently loadable Unity scene.
```

```text
One world = Bootstrap + Persistent Systems + World Coordination + additively streamed sector scenes.
```

The source of truth remains world manifests, sector manifests, structured city data, graphs, solver reports, and runtime state data. Unity scenes must be reproducible from those files.
