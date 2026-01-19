# models.py - Data models for the Adaptive Exercise API
# Pydantic enforces these structures - wrong data = error

from enum import Enum
from pydantic import BaseModel


# ============================================================
# ENUMS - Controlled vocabularies (only these values allowed)
# ============================================================

class Equipment(str, Enum):
    """What equipment the exercise uses"""
    barbell = "barbell"
    dumbbell = "dumbbell"
    kettlebell = "kettlebell"
    machine = "machine"
    cable = "cable"
    bodyweight = "bodyweight"
    resistance_band = "resistance_band"
    medicine_ball = "medicine_ball"
    stability_ball = "stability_ball"
    trx = "trx"
    other = "other"


class Category(str, Enum):
    """Movement pattern category"""
    push = "push"
    pull = "pull"
    hinge = "hinge"
    squat = "squat"
    lunge = "lunge"
    carry = "carry"
    rotation = "rotation"
    core = "core"
    cardio = "cardio"
    mobility = "mobility"


class BodyRegion(str, Enum):
    """Body region for beginners"""
    chest = "chest"
    back = "back"
    shoulders = "shoulders"
    arms = "arms"
    core = "core"
    legs = "legs"
    lower_leg = "lower_leg"
    full_body = "full_body"


class Position(str, Enum):
    """Body position required for the exercise"""
    standing = "standing"
    seated_unsupported = "seated_unsupported"
    seated_supported = "seated_supported"
    lying_prone = "lying_prone"          # face down
    lying_supine = "lying_supine"        # face up
    lying_side = "lying_side"
    kneeling = "kneeling"
    quadruped = "quadruped"              # hands and knees


class MovementSpeed(str, Enum):
    """How fast the movement needs to be"""
    slow_controlled = "slow_controlled"
    moderate = "moderate"
    explosive = "explosive"


class Level(str, Enum):
    """Generic level for various requirements"""
    none = "none"
    low = "low"
    moderate = "moderate"
    high = "high"


class VariantType(str, Enum):
    """The three variant types"""
    base = "base"
    seated = "seated"
    simplified = "simplified"


# ============================================================
# MUSCLE GROUPS - Precise and grouped
# ============================================================

class MuscleGroup(str, Enum):
    """Readable muscle groups for beginners"""
    chest = "chest"
    back = "back"
    shoulders = "shoulders"
    biceps = "biceps"
    triceps = "triceps"
    forearms = "forearms"
    core = "core"
    glutes = "glutes"
    quadriceps = "quadriceps"
    hamstrings = "hamstrings"
    calves = "calves"
    ankles = "ankles"
    traps = "traps"
    hip_flexors = "hip_flexors"
    adductors = "adductors"
    abductors = "abductors"


class MusclePrecise(str, Enum):
    """Anatomically precise muscle names"""
    # Chest
    pectoralis_major_clavicular = "pectoralis_major_clavicular"  # upper chest
    pectoralis_major_sternal = "pectoralis_major_sternal"        # mid/lower chest
    pectoralis_minor = "pectoralis_minor"
    
    # Back
    latissimus_dorsi = "latissimus_dorsi"
    rhomboids = "rhomboids"
    teres_major = "teres_major"
    teres_minor = "teres_minor"
    erector_spinae = "erector_spinae"
    
    # Shoulders
    anterior_deltoid = "anterior_deltoid"
    lateral_deltoid = "lateral_deltoid"
    posterior_deltoid = "posterior_deltoid"
    rotator_cuff = "rotator_cuff"
    
    # Traps
    trapezius_upper = "trapezius_upper"
    trapezius_middle = "trapezius_middle"
    trapezius_lower = "trapezius_lower"
    
    # Arms
    biceps_long_head = "biceps_long_head"
    biceps_short_head = "biceps_short_head"
    brachialis = "brachialis"
    brachioradialis = "brachioradialis"
    triceps_long_head = "triceps_long_head"
    triceps_lateral_head = "triceps_lateral_head"
    triceps_medial_head = "triceps_medial_head"
    
    # Forearms
    wrist_flexors = "wrist_flexors"
    wrist_extensors = "wrist_extensors"
    
    # Core
    rectus_abdominis = "rectus_abdominis"
    obliques_internal = "obliques_internal"
    obliques_external = "obliques_external"
    transverse_abdominis = "transverse_abdominis"
    
    # Glutes
    gluteus_maximus = "gluteus_maximus"
    gluteus_medius = "gluteus_medius"
    gluteus_minimus = "gluteus_minimus"
    
    # Upper legs
    rectus_femoris = "rectus_femoris"
    vastus_lateralis = "vastus_lateralis"
    vastus_medialis = "vastus_medialis"
    vastus_intermedius = "vastus_intermedius"
    biceps_femoris = "biceps_femoris"
    semitendinosus = "semitendinosus"
    semimembranosus = "semimembranosus"
    
    # Hip
    iliopsoas = "iliopsoas"
    tensor_fasciae_latae = "tensor_fasciae_latae"
    adductor_magnus = "adductor_magnus"
    adductor_longus = "adductor_longus"
    gracilis = "gracilis"
    
    # Lower leg - YOUR ANKLE MUSCLES
    gastrocnemius = "gastrocnemius"
    soleus = "soleus"
    tibialis_anterior = "tibialis_anterior"
    tibialis_posterior = "tibialis_posterior"
    peroneus_longus = "peroneus_longus"
    peroneus_brevis = "peroneus_brevis"


# ============================================================
# VARIANT MODEL - One of the three variants
# ============================================================

class ExerciseVariant(BaseModel):
    """A single variant (base, seated, or simplified) of an exercise"""
    
    variant_type: VariantType
    instructions: str
    position: Position
    movement_speed: MovementSpeed
    fall_risk: Level
    requires_balance: Level
    requires_core_stability: Level
    impact_level: Level
    requires_grip_strength: Level
    can_safely_bail: bool


# ============================================================
# EXERCISE MODEL - The main exercise with all variants
# ============================================================

class Exercise(BaseModel):
    """Complete exercise with all three variants"""
    
    id: str
    name: str
    equipment: Equipment
    category: Category
    body_region: BodyRegion
    can_be_unilateral: bool
    
    # Muscle targeting - precise and grouped
    primary_muscles_precise: list[MusclePrecise]
    primary_muscles_group: list[MuscleGroup]
    secondary_muscles_precise: list[MusclePrecise]
    secondary_muscles_group: list[MuscleGroup]
    
    # The three variants
    variants: dict[VariantType, ExerciseVariant]


# ============================================================
# RESPONSE MODELS - What the API returns
# ============================================================

class ExerciseList(BaseModel):
    """List of exercises with count"""
    count: int
    exercises: list[Exercise]
