# `utils` 

## Overview

The `utils` package contains all the useful functions and classes, mixins, Enums, abstract classes and interfaces.

## Package Structure
- [src/](Modules)utils/ - package, contains helper functions, mixins, and abstract classes
    - [abstract/](abstract) - package, contains base abstract classes
	    - [enum](utils/abstract/enum) - base Enum class with  default implementation
        - [[http_client]] - base HTTP client implementation
        - [[repository]] - base repository class
        - [[service]] - base service class
        - [unit_of_work](modules/utils/abstract/unit_of_work) - base unit of work class
	- [enums/](utils/enums) - package, contains reusable enums
		- [settings](utils/enums/settings) - module, contains Enum classes for [`settings`](utils/settings) module
    - [mixins/](mixins) - package, contains reusable mixins
        - [[singletone]] - singleton pattern implementation
        - [[sqlalchemy]] - SQLAlchemy-related mixins
    - [[imports]] - utility for dynamic imports
    - [[settings]] - application settings helper

___

## Best Practices

If you want to add a new utility, you need to determine exactly where it should be located. It depends on her type. Here are recommendations for locating your new utility

### Defining the utility

First, it's worth understanding whether your feature is a utility at all. Here are a number of signs of the utility:
- The feature is not an entire module or package capable of working independently.
- The feature is not part of existing modules that are not related to utilities, such as Services or Repositories.
- The feature is too small to place it in the root directory [`src/`](Modules) as a module or create a separate package for it.
- The feature does not implement specific business logic or data processing, but rather is a rather **abstract** and/or **universal** and/or **reuseable tool** (such as `Enum` classes, abstract classes, various clients or connection interfaces to non-relational repositories (`S3`, `MongoDB`) or APIs, email or log sending functions, auxiliary assembly functions, mathematical or other calculation functions, etc.)

If your feature meets all or many criteria, it is most likely a utility and should be placed in this package.

### Determining the location of the utility

So, you have successfully identified that your feature is a utility, now you need to determine where to place it in the file structure of this package. Perhaps your utility falls within the scope of one of the existing packages.

Here are some recommendations for determining such a case.:
- Does your utility inherit from `ABC` or `ABCMeta` or is it otherwise defined as an abstract or interface? Then it's worth adding it to the [`abstract`](modules/utils/abstract) package
- Is your utility a utility class that gives other classes special properties? Then you should add the postscript `Mixin` to its name and add it to the [`mixins`](modules/utils/mixins) package
- Is your utility designed to enumerate and isolate hardcore constants? Add it to [`enums`](modules/utils/enums)

Perhaps your utility extends the functionality of a package, for example [`imports`](modules/utils/imports), then you should expand it to `package`.

#### Extension of `module` to `package`
##### 1. Package Definition

Create a directory with the same name as the expandable module. `package`, unlike `module`, is an entire directory containing modules - files with the `.py` extension and containing `python` code.

##### 2. Creating `__init__`

 Although in recent versions of python, the import system does not need the service module __init__ to identify a directory as a package, many libraries and utilities such as pytest or pydoc still need it. Therefore, we recommend that you always create such a module for your packages. In this module, you can import and list using `__all__` the key variables and classes that you imported from the extensible module, as well as define a call to auxiliary assembly functions, such as [`load_common`](utils/imports#`load_common`).

##### 3. Separation of the `module`

Now divide the extensible module into its component parts, for example, into classes or sets of functions, divided by topic or scope, and put them into modules inside your package. After moving all the component parts of the module, it should be deleted to avoid import conflicts.

##### 4. Definition of `__all__`

Now import all the elements used outside the package from the package modules into the `__init__` package. If your modules are separated according to the principle of different ways of implementing the same interface or using different libraries, create a common `alias` inside `__init__` and set a conditional import for different instances. You can see how it works in the [`database`](modules/database) package. Now create a variable `__all__` and put in it a list of strings - the names of all variables, modules and packages imported from this package.