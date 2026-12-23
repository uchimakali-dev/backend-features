from jinja2 import Environment,FileSystemLoader
import os


TEMPATE_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "templates"
)

environment = Environment(
    loader=FileSystemLoader(TEMPATE_DIR),
    autoescape=True
)

def render_template(template_name,context):

    template = environment.get_template(template_name)

    return template.render(**context)