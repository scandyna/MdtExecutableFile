from conan import ConanFile
from conan.tools.cmake import CMakeToolchain

# NOTE: this recipe is only to install dependnecies.
#       to create packages, see packaging subfolder
class MdtExecutableFileConan(ConanFile):
  name = "mdtexecutablefile"
  license = "BSD 3-Clause"
  url = "https://gitlab.com/scandyna/mdtexecutablefile"
  description = "C++ library to help reading and partially editing some binary files like ELF and Pe."
  settings = "os", "compiler", "build_type", "arch"
  options = {"shared": [True, False]}
  default_options = {"shared": True}
  generators = "CMakeDeps", "VirtualBuildEnv"

  def requirements(self):
    # Due to a issue using GitLab Conan repository,
    # version ranges are not possible.
    # See https://gitlab.com/gitlab-org/gitlab/-/issues/333638
    self.requires("qt/6.8.3")
    # self.requires("boost/1.88.0")
    # self.requires("MdtCMakeConfig/0.0.5@scandyna/testing")

  def build_requirements(self):
    self.test_requires("catch2/2.13.10")
    self.test_requires("mdtcmakemodules/0.22.0@scandyna/testing")

  def generate(self):
    tc = CMakeToolchain(self)
    # tc.variables["FROM_CONAN_PROJECT_VERSION"] = self.version
    tc.generate()
