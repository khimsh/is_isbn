=======
History
=======

0.3.0 (2026-12-05)
------------------

* Accept ISBN-10s whose check digit is ``X`` (for example ``0-8044-2957-X``);
  they were always rejected before.
* Reject 13-digit numbers that don't start with 978 or 979. Other EAN-13
  barcodes with a valid checksum used to pass.
* Return ``False`` instead of raising ``ValueError`` for input containing
  non-ASCII digits such as ``²``.
* **Stricter input.** Only hyphens and spaces are allowed as separators, and
  any other character makes the ISBN invalid. Inputs such as
  ``978.9941.445.26.2``, ``0306406152 (paperback)`` or
  ``97w8-994e1-44r5-51r-4e`` used to pass and now return ``False``.
* Allow an ``ISBN`` label in front of the number, such as ``ISBN 0306406152``,
  ``ISBN: 978-0-306-40615-7`` or ``ISBN-13: 978-0-306-40615-7``. When the label
  gives a length, the number must have that length.

0.2.0 (2026-12-04)
------------------

* Require Python 3.10 or newer; tested on 3.10 to 3.14.
* Move packaging from setup.py/setup.cfg to pyproject.toml.
* Replace Travis CI with GitHub Actions, publishing to PyPI via trusted publishing.
* Update development dependencies.

0.1.0 (2019-08-30)
------------------

* First release on PyPI.
