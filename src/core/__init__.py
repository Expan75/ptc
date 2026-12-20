"""ptc core module - flattened structure"""
from .component import component, _COMPONENT_REGISTRY
from .template import template, _TEMPLATE_REGISTRY
from .types import Component, Template, RenderOutputChannel, Render
from .utils import directory