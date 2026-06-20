---
name: multimedia-processing
description: Use when handling images, diagrams, charts, or other multimedia content in research papers. Manages extraction and analysis of visual elements.
---

# Multimedia Processing Skill

This skill handles multimedia content extraction and processing from research papers.

## Supported Media Types

- **Images**: Extract and analyze figures from PDFs
- **Diagrams**: Process flowcharts and technical diagrams
- **Charts**: Handle graphs, plots, and visualizations
- **Tables**: Extract and structure table data

## When to Use

Use this skill when:
- Working with `utils/multimedia.py`
- Extracting images from PDFs
- Processing visual content
- Analyzing diagrams or charts
- Improving multimedia handling
- Debugging image extraction

## Processing Pipeline

1. **Detection**: Identify multimedia elements in documents
2. **Extraction**: Remove images/tables from PDFs
3. **Analysis**: Extract meaning from visual content
4. **Integration**: Incorporate media context into summaries

## Related Files

- `utils/multimedia.py` - Multimedia handling module
- `utils/pdf_loader.py` - PDF parsing (used for extraction)
- `app.py` - Integration point

## Common Tasks

1. Extract images from papers
2. Analyze figures and diagrams
3. Process table content
4. Generate captions for images
5. Handle complex layouts
6. Integrate media into responses
