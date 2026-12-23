"""Backwards-compatibility schema stub for legacy captcha registry records."""

from zope import schema
from zope.interface import Interface

from eea.kitkat import EEAMessageFactory as _


class ICaptchaSettings(Interface):
    """Legacy schema kept for ZODB plone.registry backwards compatibility."""

    server = schema.TextLine(
        title=_("Captcha URL"),
        description=_("Captcha siteverify URL"),
        default="https://api.friendlycaptcha.com/api/v1/siteverify",
    )

    username = schema.TextLine(
        title=_("Captcha API KEY"), description=("Captcha API KEY"), default=""
    )

    password = schema.TextLine(  # betterleaks:allow
        title=_("Captcha API SECRET"), description=("Captcha API SECRET"), default=""
    )

    timeout = schema.Int(
        title=_("Timeout"), description=_("Request timeout"), default=5
    )
