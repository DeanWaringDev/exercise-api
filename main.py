# main.py - Entry point for the Exercise API

# FastAPI is the framework - handles routing, validation, docs
from fastapi import FastAPI, Query, HTTPException

# Import our models - these enforce the data structure
from models import (
    Exercise, 
    ExerciseVariant, 
    ExerciseList,
    Equipment, 
    Category, 
    BodyRegion,
    Position, 
    MovementSpeed, 
    Level, 
    VariantType,
    MuscleGroup, 
    MusclePrecise
)

# Create the app instance
app = FastAPI(
    title="Adaptive Exercise API",
    description="Exercise database designed for athletes with disabilities. Every exercise includes base, seated, and simplified variants with detailed physical requirements.",
    version="0.1.0"
)


# ============================================================
# SAMPLE DATA - This will later come from a database
# ============================================================

# Creating an exercise using our models - notice the type safety!
lateral_raise = Exercise(
    id="lateral-raise-dumbbell",
    name="Lateral Raise (Dumbbell)",
    equipment=Equipment.dumbbell,
    category=Category.pull,
    body_region=BodyRegion.shoulders,
    can_be_unilateral=True,
    primary_muscles_precise=[MusclePrecise.lateral_deltoid],
    primary_muscles_group=[MuscleGroup.shoulders],
    secondary_muscles_precise=[MusclePrecise.anterior_deltoid, MusclePrecise.trapezius_upper],
    secondary_muscles_group=[MuscleGroup.shoulders, MuscleGroup.traps],
    variants={
        VariantType.base: ExerciseVariant(
            variant_type=VariantType.base,
            instructions="Stand with feet shoulder-width apart, dumbbells at sides. Raise arms out to sides until parallel with floor. Lower with control.",
            position=Position.standing,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.moderate,
            requires_core_stability=Level.low,
            impact_level=Level.none,
            requires_grip_strength=Level.moderate,
            can_safely_bail=True
        ),
        VariantType.seated: ExerciseVariant(
            variant_type=VariantType.seated,
            instructions="Sit on bench with back supported. Dumbbells at sides. Raise arms out to sides until parallel with floor. Lower with control.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.moderate,
            can_safely_bail=True
        ),
        VariantType.simplified: ExerciseVariant(
            variant_type=VariantType.simplified,
            instructions="Sit supported. Raise arms only to 45 degrees (half range). Focus on control over height. Can use lighter weights or resistance bands.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        )
    }
)


leg_press = Exercise(
    id="leg-press-machine",
    name="Leg Press (Machine)",
    equipment=Equipment.machine,
    category=Category.squat,
    body_region=BodyRegion.legs,
    can_be_unilateral=True,  # Can do single leg
    primary_muscles_precise=[MusclePrecise.rectus_femoris, MusclePrecise.vastus_lateralis, MusclePrecise.vastus_medialis],
    primary_muscles_group=[MuscleGroup.quadriceps],
    secondary_muscles_precise=[MusclePrecise.gluteus_maximus, MusclePrecise.biceps_femoris],
    secondary_muscles_group=[MuscleGroup.glutes, MuscleGroup.hamstrings],
    variants={
        VariantType.base: ExerciseVariant(
            variant_type=VariantType.base,
            instructions="Sit in leg press machine with back flat against pad. Feet shoulder-width on platform. Lower weight by bending knees to 90 degrees. Press through heels to extend.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.low,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        ),
        VariantType.seated: ExerciseVariant(
            variant_type=VariantType.seated,
            instructions="Same as base - already a seated exercise. Ensure back is fully supported by pad throughout movement.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        ),
        VariantType.simplified: ExerciseVariant(
            variant_type=VariantType.simplified,
            instructions="Reduced range of motion - lower only to 45 degree knee bend. Use lighter weight. Focus on controlled movement throughout.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        )
    }
)


bicep_curl = Exercise(
    id="bicep-curl-dumbbell",
    name="Bicep Curl (Dumbbell)",
    equipment=Equipment.dumbbell,
    category=Category.pull,
    body_region=BodyRegion.arms,
    can_be_unilateral=True,
    primary_muscles_precise=[MusclePrecise.biceps_long_head, MusclePrecise.biceps_short_head],
    primary_muscles_group=[MuscleGroup.biceps],
    secondary_muscles_precise=[MusclePrecise.brachialis, MusclePrecise.brachioradialis],
    secondary_muscles_group=[MuscleGroup.forearms],
    variants={
        VariantType.base: ExerciseVariant(
            variant_type=VariantType.base,
            instructions="Stand with dumbbells at sides, palms forward. Curl weights toward shoulders keeping elbows stationary. Lower with control.",
            position=Position.standing,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.low,
            requires_core_stability=Level.low,
            impact_level=Level.none,
            requires_grip_strength=Level.moderate,
            can_safely_bail=True
        ),
        VariantType.seated: ExerciseVariant(
            variant_type=VariantType.seated,
            instructions="Sit on bench with back supported. Curl dumbbells toward shoulders. Keep elbows at sides throughout movement.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.moderate,
            can_safely_bail=True
        ),
        VariantType.simplified: ExerciseVariant(
            variant_type=VariantType.simplified,
            instructions="Seated with arm supported on thigh or preacher pad. Curl through partial range if needed. Can alternate arms for focus.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        )
    }
)


chest_press = Exercise(
    id="chest-press-machine",
    name="Chest Press (Machine)",
    equipment=Equipment.machine,
    category=Category.push,
    body_region=BodyRegion.chest,
    can_be_unilateral=True,  # Many machines allow single arm
    primary_muscles_precise=[MusclePrecise.pectoralis_major_sternal, MusclePrecise.pectoralis_major_clavicular],
    primary_muscles_group=[MuscleGroup.chest],
    secondary_muscles_precise=[MusclePrecise.anterior_deltoid, MusclePrecise.triceps_lateral_head],
    secondary_muscles_group=[MuscleGroup.shoulders, MuscleGroup.triceps],
    variants={
        VariantType.base: ExerciseVariant(
            variant_type=VariantType.base,
            instructions="Sit with back against pad, grip handles at chest level. Press forward until arms extended. Return with control.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.low,
            impact_level=Level.none,
            requires_grip_strength=Level.moderate,
            can_safely_bail=True
        ),
        VariantType.seated: ExerciseVariant(
            variant_type=VariantType.seated,
            instructions="Same as base - already seated and supported. Ensure seat height positions handles at mid-chest.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.moderate,
            can_safely_bail=True
        ),
        VariantType.simplified: ExerciseVariant(
            variant_type=VariantType.simplified,
            instructions="Reduced range of motion - don't fully extend arms. Lighter weight with focus on chest contraction. Can do single arm for focus.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        )
    }
)


ankle_dorsiflexion = Exercise(
    id="ankle-dorsiflexion-band",
    name="Ankle Dorsiflexion (Resistance Band)",
    equipment=Equipment.resistance_band,
    category=Category.mobility,
    body_region=BodyRegion.lower_leg,
    can_be_unilateral=True,
    primary_muscles_precise=[MusclePrecise.tibialis_anterior],
    primary_muscles_group=[MuscleGroup.ankles],
    secondary_muscles_precise=[],
    secondary_muscles_group=[],
    variants={
        VariantType.base: ExerciseVariant(
            variant_type=VariantType.base,
            instructions="Sit with leg extended. Loop band around foot, anchor behind you. Pull toes toward shin against resistance. Hold briefly, return with control.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        ),
        VariantType.seated: ExerciseVariant(
            variant_type=VariantType.seated,
            instructions="Same as base - performed seated. Can be done in wheelchair with leg extended on support.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.low,
            can_safely_bail=True
        ),
        VariantType.simplified: ExerciseVariant(
            variant_type=VariantType.simplified,
            instructions="No resistance - just practice the movement. Pull toes toward shin, hold 2 seconds, release. Focus on control and full range.",
            position=Position.seated_supported,
            movement_speed=MovementSpeed.slow_controlled,
            fall_risk=Level.low,
            requires_balance=Level.none,
            requires_core_stability=Level.none,
            impact_level=Level.none,
            requires_grip_strength=Level.none,
            can_safely_bail=True
        )
    }
)


# Collection of all exercises
EXERCISES: list[Exercise] = [
    lateral_raise,
    leg_press,
    bicep_curl,
    chest_press,
    ankle_dorsiflexion,
]


# ============================================================
# ENDPOINTS
# ============================================================

@app.get("/")
def root():
    """Health check - confirms the API is running"""
    return {"status": "running", "message": "Adaptive Exercise API"}


@app.get("/exercises", response_model=ExerciseList)
def get_exercises(
    # All parameters are optional - only filter if provided
    body_region: BodyRegion | None = Query(None, description="Filter by body region"),
    category: Category | None = Query(None, description="Filter by movement category"),
    equipment: Equipment | None = Query(None, description="Filter by equipment type"),
    muscle_group: MuscleGroup | None = Query(None, description="Filter by muscle group (primary or secondary)"),
    muscle_precise: MusclePrecise | None = Query(None, description="Filter by precise muscle"),
    can_be_unilateral: bool | None = Query(None, description="Filter by unilateral capability"),
):
    """
    Get all exercises with optional filters.
    
    Filters can be combined - returns exercises matching ALL specified criteria.
    """
    results = EXERCISES
    
    # Apply each filter if provided
    if body_region:
        results = [e for e in results if e.body_region == body_region]
    
    if category:
        results = [e for e in results if e.category == category]
    
    if equipment:
        results = [e for e in results if e.equipment == equipment]
    
    if muscle_group:
        results = [e for e in results if (
            muscle_group in e.primary_muscles_group or 
            muscle_group in e.secondary_muscles_group
        )]
    
    if muscle_precise:
        results = [e for e in results if (
            muscle_precise in e.primary_muscles_precise or 
            muscle_precise in e.secondary_muscles_precise
        )]
    
    if can_be_unilateral is not None:
        results = [e for e in results if e.can_be_unilateral == can_be_unilateral]
    
    return ExerciseList(count=len(results), exercises=results)


@app.get("/exercises/{exercise_id}", response_model=Exercise)
def get_exercise(exercise_id: str):
    """Get a single exercise by ID"""
    for exercise in EXERCISES:
        if exercise.id == exercise_id:
            return exercise
    raise HTTPException(status_code=404, detail="Exercise not found")
