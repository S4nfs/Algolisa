# A package is a directory that contains a special file called __init__.py, which allows it to be treated as a Python package, A module is just a python file whereas a package can contain multiple modules and sub-packages.

import ordertools
total = 25
if ordertools.validation.is_valid_total(total):
    print(ordertools.formatting.format_total(total))