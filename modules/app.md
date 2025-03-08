# `app` 

## Overview

The `app` package contains everything necessary for the correct launch and operation of a web application, namely [configuration](config) and [lifecycle settings](contextmanager#lifespan).

## Package Structure
- [src/](Modules)app/ - package, contains application-wide configurations and lifecycle management
    - [[config]] - application settings and environment configurations
    - [[contextmanager]] - lifespan management for startup and shutdown events
