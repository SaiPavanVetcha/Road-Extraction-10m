# Target resolution for the entire pipeline
TARGET_RES = 10.0          # metres

# Quality gates
MIN_VALID_PCT = 50.0       # min optical–SAR overlap %
REQUIRED_SAR_PRODUCTS = 2

# Patch extraction
PATCH_SIZE = 256
STRIDE = 128
CHANNELS_PER_TILE = 7      # 4 optical + 2 SAR + validity

# Road class buffers (metres) – scaled for 10 m
# Class 1 = minor, 2 = secondary, 3 = major
CLASS_BUFFER = {
    1: 5.0,    # ~0.5 pixel
    2: 8.0,    # ~0.8 pixel
    3: 12.0,   # ~1.2 pixel
}

MIN_ROAD_LENGTH_M = 20.0