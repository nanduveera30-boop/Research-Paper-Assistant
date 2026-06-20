# Plan: {{ feature_name }}

## Overview
{{ overview }}

## Implementation Steps
{% for step in steps %}
### {{ loop.index }}. {{ step.title }}
- **Effort**: {{ step.effort }}
- **Description**: {{ step.description }}
{% endfor %}

## Dependencies
{% for dep in dependencies %}
- {{ dep }}
{% endfor %}
