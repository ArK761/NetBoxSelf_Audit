from django import template

register = template.Library()


@register.filter(name="tr")
def translate(key, lang):
    """{{ "ui.generate"|tr:lang }}"""
    from ..i18n import tr

    return tr(key, lang or "en")


@register.simple_tag
def trf(key, lang, **values):
    """{% trf "ui.changes_count" lang total=report.total %}"""
    from ..i18n import tr

    return tr(key, lang or "en", **values)


@register.simple_tag
def plugin_version():
    """'NetBoxSelf Audit v1.0.0 · <commit>' (commit of the pip install from git, if known)."""
    from importlib import metadata

    from .. import config

    commit = ""
    try:
        import json

        dist = metadata.distribution("netbox-self-audit")
        raw = dist.read_text("direct_url.json")
        commit = (json.loads(raw).get("vcs_info", {}) or {}).get("commit_id", "") if raw else ""
    except Exception:
        pass
    text = f"{config.verbose_name} v{config.version}"
    return f"{text} · {commit}" if commit else text
