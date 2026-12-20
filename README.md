# Component

```python
from ptc.core import directory, component, template


@component(filename="main.py")
def entrypoint(message: str) -> str:
  """hello world entrypoint for a python app"""

  return f'''
    def main():
      """Primary entrypoint of application"""
      print("hello, {message}!")

    if __name__ == "__main__":
      main()
  '''


@template
def python_app(args: TemplateArgs) -> Render:
  return directory(
    "src",
    entrypoint(message="world")
  )
```

Each template or component is also automatically indexed and searchable. This is useful for guiding AI generation. Once code blocks are specified as either @templates or @component, use PTC to render them:

```bash
ptc component|template list -s "python,main.py"
ptc component|template render --args '{}' --stdout
```

## Why?

Code generation via LLMs is cheap but difficult to constrain in terms of patterns. By building a component library, you can generate new structures that align with your intended ways of working.
