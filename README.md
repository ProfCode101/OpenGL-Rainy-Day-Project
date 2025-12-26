# House in Rainy Day

An interactive OpenGL-based animation featuring a house scene with realistic rain effects and dynamic day/night transitions.

## Features

- **Animated Rain**: 1000 rain drops falling with realistic physics and wind effects
- **3D House Scene**: Detailed house with roof, windows, door, and door knob
- **Background Trees**: Multiple trees creating a natural landscape
- **Dynamic Sky**: Smooth transition between day and night sky colors
- **Interactive Controls**: Adjust rain direction and lighting in real-time
- **Smooth Animation**: Continuous rain animation with automatic drop recycling

## Requirements

- Python 3.x
- PyOpenGL
- PyOpenGL-accelerate (optional, for better performance)

## Installation

1. Clone or download this repository

2. Install the required dependencies:

```bash
pip install PyOpenGL PyOpenGL-accelerate
```

Or if you're using conda:

```bash
conda install -c conda-forge pyopengl
```

**Note**: On some systems, you may also need to install GLUT:
- **Windows**: GLUT is typically included with PyOpenGL
- **Linux**: `sudo apt-get install freeglut3-dev` (Ubuntu/Debian) or `sudo yum install freeglut-devel` (Fedora/RHEL)
- **macOS**: GLUT is usually pre-installed

## Usage

Run the program:

```bash
python House_in_Rainy_Day.py
```

## Controls

- **Left Arrow Key**: Decrease rain slant (wind direction)
- **Right Arrow Key**: Increase rain slant (wind direction)
- **Up Arrow Key**: Brighten the scene (move towards day)
- **Down Arrow Key**: Darken the scene (move towards night)

## Project Structure

```
Opengl Rainy day project/
├── House_in_Rainy_Day.py    # Main application file
└── README.md                 # This file
```

## Technical Details

### Configuration Variables

You can modify these variables at the top of the script to customize the scene:

- `window_width`: Window width (default: 2000)
- `window_height`: Window height (default: 1000)
- `n_drops`: Number of rain drops (default: 1000)
- `rain_drop_speed`: Speed of rain drops (default: 10)
- `rain_drop_length`: Length of each rain drop (default: 20)
- `max_slant`: Maximum rain slant angle (default: 13)

### Rendering

The project uses OpenGL's immediate mode rendering with:
- `GL_TRIANGLES` for solid shapes (house, trees, sky)
- `GL_LINES` for rain drops and window details
- Gradient color interpolation for smooth day/night transitions

### Animation Loop

The rain animation continuously updates:
- Rain drops fall downward and move horizontally based on wind slant
- Drops that fall below the screen are recycled at the top
- Drops that move off-screen horizontally wrap around

## License

This project is open source and available for educational purposes.

## Author

Created as an OpenGL graphics programming project.

