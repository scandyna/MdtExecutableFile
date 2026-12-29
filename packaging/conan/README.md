# Create a Conan package

To create a package:
```bash
conan create --version 0.0.0 --user scandyna --channel testing packaging/conan/mdtexecutablefilecore --profile:build $CONAN_PROFILE_BUILD --profile:host $CONAN_PROFILE_HOST --settings:build build_type=Release --settings:host build_type=$BUILD_TYPE
```
