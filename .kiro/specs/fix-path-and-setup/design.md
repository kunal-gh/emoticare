# Design Document

## Overview

This design addresses critical path and setup issues in the Mental Health Sentiment Analysis + Chatbot application. The solution focuses on making the application portable, easy to set up, and robust against missing dependencies or data files.

## Architecture

The application maintains its existing three-layer architecture:
1. **Presentation Layer** (app.py) - Streamlit UI
2. **Business Logic Layer** (sentiment.py, therapist_model.py) - Analysis and response generation
3. **Data Layer** (utils.py) - Data loading, processing, and visualization

Changes will be isolated to the data layer and project configuration files, ensuring minimal disruption to existing functionality.

## Components and Interfaces

### Modified Components

#### 1. utils.py - Data Loading Module
**Current Issue**: Hardcoded absolute path
**Solution**: Dynamic path resolution using `__file__` and `os.path`

```python
def load_data():
    """Load CSV dataset safely from the data folder."""
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    # Construct path relative to script location
    filepath = os.path.join(script_dir, 'data', 'Mental_Health_and_Social_Media_Balance_Dataset.csv')
    
    if not os.path.exists(filepath):
        return None  # Return None instead of raising exception
    
    return pd.read_csv(filepath)
```

**Interface Changes**: 
- Return type changes from `DataFrame` to `Optional[DataFrame]`
- Returns `None` instead of raising `FileNotFoundError`

#### 2. app.py - Main Application
**Enhancement**: Add error handling for missing data

```python
df = load_data()
if df is None:
    st.error("⚠️ Dataset not found. Please ensure the data file exists in the data/ directory.")
    st.stop()

insights = analyze_data(df)
```

### New Components

#### 3. requirements.txt - Dependency Specification
**Purpose**: Define all Python package dependencies with versions
**Location**: Project root directory

```
streamlit==1.28.0
transformers==4.35.0
torch==2.1.0
nltk==3.8.1
pandas==2.1.3
matplotlib==3.8.0
```

#### 4. README.md - Setup Documentation
**Purpose**: Provide clear setup and usage instructions
**Location**: Project root directory

**Sections**:
- Project description
- Prerequisites (Python 3.8+)
- Installation steps
- Running the application
- Troubleshooting

## Data Models

No changes to existing data models. The application continues to work with:

- **DataFrame Schema**: User_ID, Age, Gender, Daily_Screen_Time(hrs), Sleep_Quality(1-10), Stress_Level(1-10), Days_Without_Social_Media, Exercise_Frequency(week), Social_Media_Platform, Happiness_Index(1-10)
- **Insights Dictionary**: avg_screen_time, avg_sleep_quality, avg_stress, avg_happiness, top_platform, screen_happiness_corr, error
- **Sentiment Result**: prediction, confidence, scores

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Path resolution independence
*For any* working directory from which the application is launched, the data file path should resolve correctly to the same physical file location
**Validates: Requirements 1.1, 1.3**

### Property 2: Cross-platform path compatibility
*For any* operating system (Windows, Linux, macOS), the path construction should use the appropriate path separator and work correctly
**Validates: Requirements 1.2, 1.4**

### Property 3: Graceful degradation
*For any* state where the data file is missing, the application should display an error message and not crash
**Validates: Requirements 4.1, 4.2**

### Property 4: Dependency completeness
*For any* fresh Python environment, installing from requirements.txt should provide all packages needed to run the application without import errors
**Validates: Requirements 2.1, 2.3**

## Error Handling

### File Not Found Scenarios

1. **Data file missing**:
   - `load_data()` returns `None`
   - `app.py` detects `None` and displays user-friendly error
   - Application stops gracefully with `st.stop()`

2. **Data file corrupted**:
   - `pd.read_csv()` raises exception
   - Caught in `analyze_data()` error handling
   - Error message stored in insights dictionary

3. **Permission denied**:
   - OS-level exception caught
   - Treated same as file not found
   - User-friendly message displayed

### Model Loading Errors

1. **Transformers/torch not installed**:
   - Import error caught at module level
   - Application suggests installing dependencies
   - Provides requirements.txt reference

2. **Model download failure**:
   - Network error during first run
   - Caught in `therapist_model.py`
   - User informed to check internet connection

## Testing Strategy

### Unit Tests

**Test file**: `test_utils.py`

1. **test_load_data_with_valid_file**: Verify data loads correctly when file exists
2. **test_load_data_with_missing_file**: Verify returns None when file missing
3. **test_path_resolution**: Verify path resolves correctly from different working directories
4. **test_analyze_data_with_none**: Verify analyze_data handles None input gracefully

**Test file**: `test_app_integration.py`

1. **test_app_starts_without_data**: Verify app displays error when data missing
2. **test_app_runs_with_data**: Verify app loads successfully with valid data

### Property-Based Tests

**Framework**: Hypothesis (Python PBT library)

**Test file**: `test_properties.py`

1. **Property 1 Test**: Generate random working directories, verify path always resolves to same file
2. **Property 2 Test**: Test path construction on different OS path formats
3. **Property 3 Test**: Remove data file, verify no exceptions raised
4. **Property 4 Test**: Create fresh venv, install requirements, verify all imports succeed

### Manual Testing

1. **Cross-platform verification**: Test on Windows, Linux, macOS
2. **Fresh environment test**: Create new venv, follow README instructions
3. **User acceptance**: Run application, submit test inputs, verify responses

## Implementation Notes

### Path Resolution Strategy

Use `os.path.dirname(os.path.abspath(__file__))` instead of `os.getcwd()` because:
- `__file__` is relative to the script location, not working directory
- Works regardless of where the application is launched from
- More reliable for packaged applications

### Dependency Versions

Versions specified in requirements.txt should be:
- Recent enough to have necessary features
- Stable releases (not pre-release)
- Compatible with each other (torch/transformers compatibility is critical)
- Tested to work together

### Backward Compatibility

Changes maintain backward compatibility:
- Existing function signatures preserved where possible
- Return type changes (DataFrame → Optional[DataFrame]) are additive
- No breaking changes to public APIs

## Deployment Considerations

### First-Time Setup

1. User clones repository
2. Creates virtual environment
3. Installs dependencies from requirements.txt
4. Downloads NLTK data (automatic on first run)
5. Downloads Phi-2 model (automatic on first run, ~5GB)

### Performance Impact

- Path resolution adds negligible overhead (<1ms)
- Error handling adds minimal overhead
- No impact on model inference performance

### Future Enhancements

Potential improvements not in current scope:
- Configuration file for customizable settings
- Environment variables for advanced configuration
- Lazy model loading (load only when needed)
- Model caching optimization
- Alternative lightweight models for faster startup
