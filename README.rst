==========================
eea.kitkat
==========================
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.kitkat/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.kitkat/job/develop/display/redirect
  :alt: Develop
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.kitkat/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.kitkat/job/master/display/redirect
  :alt: Master

The eea.kitkat Plone add-on is a backend support for `volto-eea-kitkat <https://github.com/eea/volto-eea-kitkat>`_.

.. contents::

Upgrade
=======
**9.0 (Breaking)**

- Friendly Captcha browser views (``@@captcha-controlpanel``,
  ``@@captcha-verify``) and REST API endpoints (``@captchaverify``,
  ``@captchakey``) were removed from ``eea.kitkat``
- Run pending upgrades on ``eea.kitkat`` to remove the legacy captcha registry
  records (if your site used them, migrate or back up the Friendly Captcha
  settings before running the ``eea.kitkat`` upgrade)

Included Plone Add-ons
======================

`eea.cache <https://github.com/eea/eea.cache>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.cache
  :target: https://github.com/eea/eea.cache/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.cache/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.cache/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.cache/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.cache/job/develop/display/redirect
  :alt: Develop

`eea.banner <https://github.com/eea/eea.banner>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.banner
  :target: https://github.com/eea/eea.banner/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.banner/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.banner/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.banner/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.banner/job/develop/display/redirect
  :alt: Develop
  
`eea.zotero <https://github.com/eea/eea.zotero>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.zotero
  :target: https://github.com/eea/eea.zotero/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.zotero/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.zotero/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.zotero/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.zotero/job/develop/display/redirect
  :alt: Develop

`eea.api.layout <https://github.com/eea/eea.api.layout>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.api.layout
  :target: https://github.com/eea/eea.api.layout/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.api.layout/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.api.layout/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.api.layout/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.api.layout/job/develop/display/redirect
  :alt: Develop

`eea.geolocation <https://github.com/eea/eea.geolocation>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.geolocation
  :target: https://github.com/eea/eea.geolocation/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.geolocation/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.geolocation/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.geolocation/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.geolocation/job/develop/display/redirect
  :alt: Develop
  
`eea.coremetadata <https://github.com/eea/eea.coremetadata>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.coremetadata
  :target: https://github.com/eea/eea.coremetadata/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.coremetadata/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.coremetadata/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.coremetadata/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.coremetadata/job/develop/display/redirect
  :alt: Develop

`eea.schema.slate <https://github.com/eea/eea.schema.slate>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.schema.slate
  :target: https://github.com/eea/eea.schema.slate/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.schema.slate/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.schema.slate/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.schema.slate/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.schema.slate/job/develop/display/redirect
  :alt: Develop

`eea.sentry <https://github.com/eea/eea.sentry>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.sentry
  :target: https://github.com/eea/eea.sentry/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.sentry/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.sentry/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.sentry/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.sentry/job/develop/display/redirect
  :alt: Develop

`eea.volto.policy <https://github.com/eea/eea.volto.policy>`_

.. image:: https://img.shields.io/github/v/release/eea/eea.volto.policy
  :target: https://github.com/eea/eea.volto.policy/releases
  :alt: Release
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.volto.policy/master
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.volto.policy/job/master/display/redirect
  :alt: Master
.. image:: https://ci.eionet.europa.eu/buildStatus/icon?job=eea/eea.volto.policy/develop
  :target: https://ci.eionet.europa.eu/job/eea/job/eea.volto.policy/job/develop/display/redirect
  :alt: Develop

`plone.volto <https://github.com/plone/plone.volto>`_

.. image:: https://img.shields.io/pypi/v/plone.volto.svg
  :target: https://pypi.python.org/pypi/plone.volto
  :alt: Release
.. image:: https://github.com/plone/plone.volto/actions/workflows/tests.yml/badge.svg
  :target: https://github.com/plone/plone.volto/actions/workflows/tests.yml
  :alt: Tests

`plone.restapi <https://github.com/eea/plone.restapi>`_

.. image:: https://img.shields.io/pypi/v/plone.restapi.svg
  :target: https://pypi.python.org/pypi/plone.restapi
  :alt: Release
.. image:: https://github.com/plone/plone.restapi/workflows/Plone%20RESTAPI%20CI/badge.svg
  :target: https://github.com/plone/plone.restapi/actions?query=workflow%3A%22Plone+RESTAPI+CI%22
  :alt: CI
.. image:: https://coveralls.io/repos/github/plone/plone.restapi/badge.svg?branch=master
  :target: https://coveralls.io/github/plone/plone.restapi?branch=master
  :alt: Coverage
.. image:: https://readthedocs.org/projects/pip/badge
  :target: https://plonerestapi.readthedocs.org
  :alt: Docs

`collective.taxonomy <https://github.com/collective/collective.taxonomy>`_

.. image:: https://github.com/collective/collective.taxonomy/actions/workflows/main.yml/badge.svg
  :target: https://github.com/collective/collective.taxonomy/actions

Main features
=============

1. Easy to install/uninstall via Site Setup > Add-ons.
2. Will install a bundle of add-ons all together.
3. Will guarantee the integration between all the included add-ons.

Install
=======

* Add eea.kitkat to your eggs section in your buildout and
  re-run buildout::

    [buildout]
    eggs +=
      eea.kitkat

* You can download a sample buildout from:

  - https://github.com/eea/eea.kitkat/tree/master/buildouts/plone4
  - https://github.com/eea/eea.kitkat/tree/master/buildouts/plone5

* Or via docker::

    $ docker run --rm -p 8080:8080 -e ADDONS="eea.kitkat" plone

* Install *eea.kitkat* within Site Setup > Add-ons


Buildout installation
=====================

- `Plone 4+ <https://github.com/eea/eea.kitkat/tree/master/buildouts/plone4>`_
- `Plone 5+ <https://github.com/eea/eea.kitkat/tree/master/buildouts/plone5>`_


Source code
===========

- `Plone 4+ on github <https://github.com/eea/eea.kitkat>`_
- `Plone 5+ on github <https://github.com/eea/eea.kitkat>`_


Eggs repository
===============

- https://pypi.python.org/pypi/eea.kitkat
- http://eggrepo.eea.europa.eu/simple


Plone versions
==============
It has been developed and tested for Plone 4 and 5. See buildouts section above.


How to contribute
=================
See the `contribution guidelines (CONTRIBUTING.md) <https://github.com/eea/eea.kitkat/blob/master/CONTRIBUTING.md>`_.

Copyright and license
=====================

eea.kitkat (the Original Code) is free software; you can
redistribute it and/or modify it under the terms of the
GNU General Public License as published by the Free Software Foundation;
either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY
or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License
for more details.

You should have received a copy of the GNU General Public License along
with this program; if not, write to the Free Software Foundation, Inc., 59
Temple Place, Suite 330, Boston, MA 02111-1307 USA.

The Initial Owner of the Original Code is European Environment Agency (EEA).
Portions created by Eau de Web are Copyright (C) 2009 by
European Environment Agency. All Rights Reserved.


Funding
=======

EEA_ - European Environment Agency (EU)

.. _EEA: https://www.eea.europa.eu/
.. _`EEA Web Systems Training`: http://www.youtube.com/user/eeacms/videos?view=1

Secret Scanning
===============

This repository uses the Betterleaks GitHub Action to scan the current
repository content on every push and pull request. The scan uses the rules in
``.gitleaks.toml`` and uploads a ``betterleaks-report`` artifact when a finding
is detected.

If the optional SMTP secrets are configured, failed scans also send an email to
the last commit committer. The workflow expects these repository or
organization secrets:

- ``SMTP_URL``
- ``SMTP_PORT`` (optional, defaults to ``25``)
- ``SMTP_EMAIL``
- ``SMTP_PASSWORD`` (optional if the SMTP server does not require authentication)

Port ``465`` is sent with direct TLS; other ports use the default SMTP
handshake. The email includes a short finding summary from the redacted
Betterleaks report, including the redacted matched line from each finding.

There are three common outcomes:

1. Everything is OK. The ``Betterleaks / Scan for secrets`` check is green and
   no action is needed. Regular references to runtime values are OK, for example::

     token_from_cookie = request.cookies.get("auth_token")

2. A real secret was found. The check is red and the workflow log asks you to
   download the ``betterleaks-report`` artifact. Open the artifact from the
   GitHub Actions run and check the reported file, line and rule. Remove the
   committed value, move it to the proper secret store, and rotate it if it was
   exposed. A report entry looks like this::

     {
       "RuleID": "secret-literal-assignment",
       "File": "src/config.py",
       "StartLine": 12,
       "Secret": "[REDACTED]"
     }

3. The finding is a false positive. Keep the value only if it is clearly not
   sensitive, such as a test fixture, placeholder, or public example. Add
   ``betterleaks:allow`` on the same line and include a short explanation in the
   pull request::

     test_password = "admin"  #betterleaks:allow

Do not add ``betterleaks:allow`` to real credentials.
