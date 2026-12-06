|Auxjad banner|

Welcome to Auxjad's documentation
=================================

|PyPI| |Build| |Python versions| |License| |Bug report|

Auxjad is a library of auxiliary classes and functions that extends Abjad (a Python API for building
LilyPond scores) with tools for composers working with algorithmic and generative techniques. It
provides tools for transforming musical containers and generating rhythmic and pitch material, along
with other utilities that come up repeatedly when composing my own music in Abjad.

Every class and function is documented with a docstring explaining its usage (also accessible via
its ``__doc__`` attribute). Full documentation with examples is available on the `Auxjad Docs`_
website. Note that Auxjad requires `Abjad 3.4`_ and is not compatible with newer releases.

This library's code is available at the `Auxjad Repository`_ at GitHub.

Bugs can be reported through the project's `Issue Tracker`_.

This library is published under the `MIT License`_.


Installation
============

Install Auxjad using::

    ~$ pip install auxjad

Auxjad requires `Python`_ 3.11 to 3.13, `LilyPond`_ 2.24 or higher, and `Abjad`_ 3.4 (exact
version). Please note that Auxjad is **not compatible** with newer versions of Abjad.


Documentation
=============

Each member of this library is individually documented in the `Auxjad API`_ page. In the
`Score gallery`_ page, you will find examples of my own compositions created with these tools. The
`Examples of usage`_ page contains simple examples showing some of the capabilities of this library.

.. toctree::
    :hidden:
    :maxdepth: 2
    :caption: Contents

    self
    examples/index
    score_gallery/index
    api/index

.. _`Auxjad Docs`: https://gilbertohasnofb.github.io/auxjad-docs
.. _`Auxjad API`: https://gilbertohasnofb.github.io/auxjad-docs/api/index.html
.. _`Auxjad Repository`: https://github.com/gilbertohasnofb/auxjad
.. _`Examples of usage`: https://gilbertohasnofb.github.io/auxjad-docs/examples/index.html
.. _`Issue Tracker`: https://github.com/gilbertohasnofb/auxjad/issues
.. _`MIT License`: https://github.com/gilbertohasnofb/auxjad/blob/main/LICENSE
.. _`Score gallery`: https://gilbertohasnofb.github.io/auxjad-docs/score_gallery/index.html

.. _pip: https://pip.pypa.io/en/stable/
.. _`Abjad 3.4`: https://abjad.github.io/
.. _`LilyPond 2.24`: https://lilypond.org/
.. _`Python`: https://www.python.org/

.. |Auxjad banner| image:: https://raw.githubusercontent.com/gilbertohasnofb/auxjad/main/assets/auxjad-banner.png
   :target: https://github.com/gilbertohasnofb/auxjad
.. |PyPI| image:: https://img.shields.io/pypi/v/auxjad.svg?style=for-the-badge
   :target: https://pypi.python.org/pypi/auxjad
.. |Build| image:: https://img.shields.io/github/actions/workflow/status/gilbertohasnofb/auxjad/github-actions.yml?style=for-the-badge
   :target: https://github.com/gilbertohasnofb/auxjad/actions/workflows/github-actions.yml
.. |Python versions| image:: https://img.shields.io/pypi/pyversions/auxjad.svg?style=for-the-badge
   :target: https://pypi.org/project/auxjad/
.. |License| image:: https://img.shields.io/badge/license-MIT-blue?style=for-the-badge
   :target: https://github.com/gilbertohasnofb/auxjad/blob/main/LICENSE
.. |Bug report| image:: https://img.shields.io/badge/bug-report-red.svg?style=for-the-badge
  :target: https://github.com/gilbertohasnofb/auxjad/issues
