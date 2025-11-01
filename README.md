# Word Cloud Generator

A beautiful and intuitive Python application for generating word clouds from text input. This application provides a graphical user interface built with tkinter and supports various customization options.

## Features

- **Text Input**: Type directly or load text files
- **File Upload**: Support for .txt files
- **Customizable Options**:
  - Adjustable width and height
  - Maximum word count control
  - Background color picker
  - Multiple color schemes (viridis, plasma, inferno, magma, cool, hot, etc.)
  - **Shape Selection**: Choose from rectangle, circle, heart, star, or custom mask images
- **Interactive Preview**: Real-time word cloud display with zoom and scroll
- **Export Functionality**: Save word clouds as PNG or JPEG images
- **Multi-language Support**: Built-in stopwords for English and Polish
- **Custom Shapes**: Upload your own mask images for unique word cloud shapes

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Dependencies

- `wordcloud>=1.9.2` - Core word cloud generation
- `Pillow>=9.0.0` - Image processing
- `matplotlib>=3.5.0` - Color schemes and visualization
- `numpy>=1.21.0` - Numerical operations
- `tk` - GUI framework (usually included with Python)

## Usage

### Running the Application

```bash
python main.py
```

### Basic Workflow

1. **Enter Text**: Type your text in the input area or click "Load Text File" to upload a .txt file
2. **Adjust Settings**: Modify width, height, max words, background color, and color scheme as desired
3. **Choose Shape**: Select from rectangle (default), circle, heart, star, or custom mask image
4. **Generate**: Click "Generate Word Cloud" to create your visualization
5. **Export**: Use "Export Image" to save your word cloud as an image file

### Customization Options

- **Dimensions**: Set custom width and height for your word cloud
- **Word Limit**: Control how many words appear in the final image
- **Colors**: Choose from 10 different color schemes or set a custom background color
- **Shapes**: Select predefined shapes (rectangle, circle, heart, star) or upload custom mask images
- **File Formats**: Export as PNG or JPEG

## Project Structure

```
wordcloud/
├── main.py                    # Main application with GUI
├── wordcloud_generator.py     # Core word cloud generation logic
├── requirements.txt           # Python dependencies
├── README.md                 # Project documentation
├── examples/                 # Sample text files
│   ├── sample_text.txt       # English sample text
│   └── polish_text.txt       # Polish sample text
└── .github/
    └── copilot-instructions.md # GitHub Copilot configuration
```

## Code Structure

### main.py
Contains the main GUI application built with tkinter. Features include:
- Text input area with scrolling
- File upload dialog
- Customization controls (size, colors, word count)
- Real-time preview canvas with zoom/scroll
- Export functionality

### wordcloud_generator.py
Core word cloud generation engine with:
- Text preprocessing and cleaning
- Multi-language stopword filtering
- Customizable word cloud generation
- Word frequency analysis
- Support for shaped word clouds (with mask images)

## Advanced Features

### Custom Stopwords
You can add custom words to exclude from your word clouds by modifying the `custom_stopwords` parameter in the generator.

### Shaped Word Clouds
The application now supports multiple shape options:

#### Predefined Shapes
- **Circle**: Perfect circular word clouds
- **Heart**: Romantic heart-shaped layouts
- **Star**: Eye-catching star patterns
- **Rectangle**: Traditional rectangular layout (default)

#### Custom Mask Images
Upload your own black and white mask images to create word clouds in any shape:
1. Select "Custom" from the Shape dropdown
2. Click "Browse" to upload a mask image (PNG, JPG, etc.)
3. White areas in the mask will contain text, black areas will be empty

### Color Analysis & Interpretation
The application now includes detailed color analysis features:

#### Understanding Colors in Word Clouds
- **Brighter/Warmer colors** → More frequent words (higher importance)
- **Darker/Cooler colors** → Less frequent words (contextual support)
- **Size + Color** together indicate word significance

#### Color Scheme Meanings
Each colormap has specific interpretations:

- **Viridis** (Purple→Yellow): Scientific, professional - purple for rare words, yellow for common
- **Plasma** (Purple→Yellow): High contrast, modern - great for presentations
- **Inferno** (Black→Yellow): Dramatic, intense - black for rare, yellow for frequent
- **Cool** (Cyan→Magenta): Calm, trustworthy - perfect for business content
- **Hot** (Black→White): Urgent, attention-grabbing - ideal for important announcements

#### Interactive Color Analysis
Click "Analyze Colors" button to get detailed interpretation of your word cloud including:
- Colormap psychology and meaning
- Word frequency breakdown by color intensity
- Recommendations for best use cases
- Visual interpretation guide

### Word Frequency Analysis
Get detailed word frequency statistics from your text using the `get_word_frequencies()` method.

## Example Usage (Programmatic)

```python
from wordcloud_generator import WordCloudGenerator

# Create generator instance
generator = WordCloudGenerator()

# Generate rectangular word cloud
wordcloud = generator.generate_wordcloud(
    text="Your text here",
    width=800,
    height=400,
    max_words=100,
    background_color='white',
    colormap='viridis'
)

# Generate shaped word cloud (circle, heart, star)
shaped_wordcloud = generator.create_predefined_shape_wordcloud(
    text="Your text here",
    shape="circle",  # or "heart", "star"
    width=400,
    height=400,
    max_words=100,
    background_color='white',
    colormap='plasma'
)

# Generate custom shaped word cloud with mask image
custom_wordcloud = generator.create_shaped_wordcloud(
    text="Your text here",
    mask_image_path="path/to/your/mask.png",
    max_words=100,
    background_color='white',
    colormap='cool'
)

# Save to file
wordcloud.to_file("my_wordcloud.png")
shaped_wordcloud.to_file("my_circle_wordcloud.png")
custom_wordcloud.to_file("my_custom_wordcloud.png")
```

## Supported Languages

The application includes built-in stopwords for:
- English
- Polish (Polski)

Additional languages can be added by extending the `default_stopwords` set in `wordcloud_generator.py`.

## Troubleshooting

### Common Issues

1. **Import Error**: Make sure all dependencies are installed with `pip install -r requirements.txt`
2. **Empty Word Cloud**: Check that your text contains valid words after stopword removal
3. **Font Issues**: The application uses system default fonts. Custom fonts can be specified programmatically.

### Performance Tips

- For large texts, consider reducing the `max_words` parameter
- Smaller dimensions (width/height) will generate faster
- Use lighter color schemes for better performance

## Contributing

Feel free to contribute by:
- Adding new language support
- Improving the GUI
- Adding new customization options
- Fixing bugs or improving performance

## License

This project is open source. Feel free to use, modify, and distribute as needed.

## Screenshots

*Note: Screenshots would be added here showing the application interface and sample word clouds*

## Future Enhancements

Planned features:
- Additional shape templates
- More color customization options
- Batch processing for multiple files
- Integration with web sources
- Advanced text preprocessing options
- Font selection interface