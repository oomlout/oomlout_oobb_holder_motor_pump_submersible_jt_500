"""Rebuild the JT-500 holder, print catalogue and instructions."""

def run_backends(**kwargs):
    kwargs["run_oomp_populate"] = True

    kwargs["run_oomp"] = True

    kwargs["run_action"] = True
    #kwargs["run_action"] = False

    kwargs["run_scad"] = True
    # True: native recipe; False: off; "working_scad": share SCAD definitions.
    kwargs.setdefault("run_solidcraft", "working_scad")

    kwargs["run_svg"] = True

    kwargs["generate_stl"] = True

    # Rebuild native CAD and all selected exports from the recipe every run.
    kwargs["export_extras"] = kwargs.get("export_extras", True)  # STEP and PNG previews.
    kwargs["export_stl"] = kwargs.get("export_stl", True)
    kwargs["verify_solidcraft"] = kwargs.get("verify_solidcraft", False)

    import working
    working.run(**kwargs)

def main(**kwargs):
    kwargs.setdefault("render", True)
    kwargs.setdefault("samples", 40)
    kwargs.setdefault("resolution", 1100)
    kwargs.setdefault("slice_profiles", False)
    kwargs.setdefault("check_browser", True)
    kwargs.setdefault("filter", "")
    from working_populate import PART_ID
    if kwargs["filter"] not in PART_ID:
        raise ValueError(f"No JT-500 holder matches {kwargs['filter']!r}")
    import working_verify
    import working_render
    import working_3mf
    import working_documentation
    import working_validate

    working_verify.main()
    working_3mf.main(slice_profiles=kwargs["slice_profiles"])
    view = dict(render=kwargs["render"], samples=kwargs["samples"], resolution=kwargs["resolution"])
    working_render.main(**view)
    working_documentation.main(**view)
    working_validate.main(require_slice=kwargs["slice_profiles"])
    if kwargs["check_browser"]:
        from instructions import validate_browser
        validate_browser.main()


def cli():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-render", action="store_false", dest="render")
    parser.add_argument("--no-browser", action="store_false", dest="check_browser")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    parser.add_argument("--samples", type=int, default=40)
    parser.add_argument("--resolution", type=int, default=1100)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))


if __name__ == "__main__":
    cli()
    import working_showcase
    working_showcase.main(render=True)
