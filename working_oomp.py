"""Materialise the pump holder taxonomy and physical labels without desktop automation."""
from functools import lru_cache
from pathlib import Path

import yaml
from jinja2 import Template

from working_populate import ROOT, PART_ID, read_yaml
from oomp_labels import printed_codes, alpha_codes

PROJECT = "oomlout_oobb_holder_motor_pump_submersible_jt_500"


def write_text(path, text):
    payload = text.encode("utf-8")
    if path.is_file() and path.read_bytes() == payload:
        return
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(payload)
    tmp.replace(path)


@lru_cache(maxsize=4)
def label_template(root):
    path = root/"source_file/template_jinja/template_jinja_label_oomlout_76_2_mm_50_8_mm/working.svg.j2"
    return Template(path.read_text(encoding="utf-8"))


def materialise(root, source):
    import oomp
    identity = source.parent.name
    data = read_yaml(source)
    folder = root/"parts"/identity
    if source.is_symlink() or source.parent.is_symlink() or folder.is_symlink():
        raise ValueError(f"Linked catalogue entry: {identity}")
    if data.get("id", identity) != identity or oomp.get_id(**data) != identity:
        raise ValueError(f"Invalid source taxonomy: {identity}")
    target = folder/"working.yaml"
    part = read_yaml(target) if target.exists() else {}
    if part.get("id", identity) != identity:
        raise ValueError(f"Unexpected part at {target}")
    # The Jinja label is rendered here. Do not re-queue old desktop jobs with stale metadata.
    part = oomp.add_part(make_files=False, **data)
    part.pop("make_files", None)
    title = identity.replace("_", " ")
    alpha, phrase = printed_codes(part)
    url = f"https://github.com/oomlout/{PROJECT}/tree/main/parts/{identity}"
    part.update(name_space=title, name_proper=data["documentation"]["title"], name_upper=title.upper(),
                project_name=PROJECT, directory=f"parts/{identity}",
                md5_6_alpha=alpha, md5_6_alpha_upper=alpha.upper(),
                md5_6_alpha_legacy=alpha_codes(part["md5"])[0],
                bip_39_4_word_underscore=phrase, bip_39_4_word_space=phrase.replace("_", " "),
                link_github=url, link_main=url, link_redirect=url)
    part.setdefault("url_chat", "")
    label = label_template(root).render(p=part)
    write_text(target, yaml.dump(part, Dumper=getattr(yaml, "CSafeDumper", yaml.SafeDumper),
                                 allow_unicode=True, indent=4))
    write_text(folder/"label_oomp.svg", label)
    return part


def main(**kwargs):
    root = Path(kwargs.get("root", ROOT))
    return materialise(root, root/"parts_source"/PART_ID/"working.yaml")


if __name__ == "__main__":
    main()
