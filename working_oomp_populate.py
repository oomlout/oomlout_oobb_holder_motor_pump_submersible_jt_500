"""Write the project_base parts_source record from the JT-500 definition."""
from oomp_populate_helper import build_oomp_id, write_extras
import working_populate


def main(**kwargs):
    extras = working_populate.main(**kwargs)
    write_extras(extras)
    return extras


def define_documentation(**kwargs):
    doc = working_populate.read_yaml(working_populate.SOURCE/"assembly.yaml")
    for key in ("project_url", "viewer_url"):
        if key in kwargs:
            doc["book"][key] = kwargs[key]
    return doc


if __name__ == "__main__":
    main()
