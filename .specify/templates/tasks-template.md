# Tasks: {{ feature_name }}

{% for task in tasks %}
## Task {{ loop.index }}: {{ task.title }}
- [ ] {{ task.description }}
{% if task.subtasks %}
{% for subtask in task.subtasks %}
  - [ ] {{ subtask }}
{% endfor %}
{% endif %}
{% endfor %}
