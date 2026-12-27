# Distributed under the OSI-approved BSD 3-Clause License.  See accompanying
# file Copyright.txt or https://cmake.org/licensing for details.

# Using Conan with CMakeDeps breaks using $<TARGET_FILE:tgt>
# See https://gitlab.com/scandyna/mdt-cmake-modules/-/issues/12
if(WIN32)
  find_file(Qt6_CORE_SHARED_LIB_PATH Qt6Core.dll Qt6Cored.dll PATH_SUFFIXES "../../../bin" REQUIRED)
  find_file(Qt6_GUI_SHARED_LIB_PATH Qt6Gui.dll Qt6Guid.dll PATH_SUFFIXES "../../../bin" REQUIRED)
else()
  find_library(Qt6_CORE_SHARED_LIB_PATH libQt6Core.so.6 REQUIRED)
  find_library(Qt6_GUI_SHARED_LIB_PATH libQt6Gui.so.6 REQUIRED)
endif()

message(DEBUG "Qt6_CORE_SHARED_LIB_PATH: ${Qt6_CORE_SHARED_LIB_PATH}")
message(DEBUG "Qt6_GUI_SHARED_LIB_PATH: ${Qt6_GUI_SHARED_LIB_PATH}")


add_library(TestBinariesUtils STATIC
  TestBinariesUtils.cpp
)

target_include_directories(TestBinariesUtils
  PUBLIC
   $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}>
   $<BUILD_INTERFACE:${CMAKE_CURRENT_BINARY_DIR}>
)

target_link_libraries(TestBinariesUtils
  PUBLIC
    Qt6::Core
    TestLib
)

target_compile_definitions(TestBinariesUtils
  PRIVATE
    TEST_SHARED_LIBRARY_FILE_PATH="$<TARGET_FILE:testSharedLibrary>"
    QT6_CORE_FILE_PATH="${Qt6_CORE_SHARED_LIB_PATH}"
    TEST_STATIC_LIBRARY_FILE_PATH="$<TARGET_FILE:testStaticLibrary>"
    TEST_DYNAMIC_EXECUTABLE_FILE_PATH="$<TARGET_FILE:testExecutableDynamic>"
)

add_dependencies(TestBinariesUtils
  testSharedLibrary
  testExecutableDynamic
  testStaticLibrary
)
