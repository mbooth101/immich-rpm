%global pypi_name onnxscript

Name:           python-%{pypi_name}
Version:        0.7.2
Release:        1%{?dist}
Summary:        Author ONNX functions and models using a subset of Python

License:        MIT
URL:            https://microsoft.github.io/onnxscript/
Source:         %{pypi_source %{pypi_name}}

BuildArch:      noarch
BuildRequires:  python3-devel
# Needed for import checks to succeed
BuildRequires:  python3-torch, python3-onnxruntime

%global _description %{expand:
ONNX Script enables developers to naturally author ONNX functions and
models using a subset of Python.}

%description %_description

%package -n     python3-%{pypi_name}
Summary:        %{summary}

%description -n python3-%{pypi_name} %_description

%prep
%autosetup -p1 -n %{pypi_name}-%{version}

%generate_buildrequires
export ONNX_SCRIPT_RELEASE=1
%pyproject_buildrequires

%build
export ONNX_SCRIPT_RELEASE=1
%pyproject_wheel

%install
export ONNX_SCRIPT_RELEASE=1
%pyproject_install
%pyproject_save_files %{pypi_name}

%check
# Exclude tools that require modules that are unpackaged
%pyproject_check_import -e "onnxscript.function_libs.tools.torch_lib.generate_*"

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
* Wed Dec 23 2026 Mat Booth <mat.booth@gmail.com> - 0.7.2-1
- Initial package
