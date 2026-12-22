# python-template-components (ptc)

## What

PTC is a framework but building templates using components defined as python functions. Once defined, _components_ can be composed into _templates_. Both templates and components can be exported and consumed in the form of a library as a normal python package.

### Case study 1: maintaining template parity three runtimes with shared CI/CD and Terraform boilerplate

### Case study 2

## Why

In an LLM era, its easy for code to sprawl, limiting the ability for platform level cohesion, especially across multiple codebases. While a lot can be accomplished via a combination of traditional QA flows (linters etc.) and agent guardrails, I personally found it difficult to express completely without relying on some form of templating.

To that end, existing templating frameworks like [Copier](https://github.com/copier-org/copier) and [cookiecutter](https://github.com/cookiecutter/cookiecutter) often fall short in expressiveness when it comes to:

1. Easily define composeable chunks with dynamic input
2. Clear primitives around composing elements at a component or file level without having to declare the file itself in an actual file hierarchy.
3. Modern interaction with agents, docs, and search for identifying suitable segments.

## How

To address this, PTC tries to model things via three primatives:

#### 1. Components - python functions returning strings for a given filename

```python
# example.py
from ptc.core import component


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
```

When rendered, you'd expect a typical entrypoint in a python programme:

```python
def main():
  """Primary entrypoint of application"""
  print("hello, {message}!")

if __name__ == "__main__":
  main()
```

#### 2. Templates - functions composing multiple components into a filesystem hierarchy

```python
from ptc.core import directory, template
from .example import entrypoint

@template
def python_app(args: TemplateArgs) -> Render:
  """A minimal python app template"""
  return directory(
    "src",
    entrypoint(message="world")
  )
```

Renders the above component in the context of a filesystem based on some initial path.

#### 3. Libraries - a collection of templates and components meant for consumption

```bash
ptc init acme
ptc compile acme # parse library into all its components and templates

# alt, compile via an upstream library
ptc compile https://github.com/acme/ptc

# stdout
Registered items:
  Components (1):
    - entrypoint: Primary entrypoint of application
  Templates (1):
    - python_app: A minimal python app template
```
