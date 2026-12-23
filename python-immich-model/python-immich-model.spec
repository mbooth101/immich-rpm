%global pypi_name immich_model

# Not released on PyPI, this is the commit pinned by immich-machine-learning
%global commit 8bf3fd1b44b0c8608f52fb6e50ddff52826576d8
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           python-immich-model
Version:        0.2.0^git%{shortcommit}
Release:        2%{?dist}
Summary:        ONNX model preparation for Immich machine learning

License:        AGPL-3.0-only
URL:            https://github.com/immich-app/ml-models
Source:         %{url}/archive/%{commit}/ml-models-%{shortcommit}.tar.gz

# Don't install models.yaml directly into site-packages
Patch:          0001-Install-the-model-catalog-inside-the-package.patch

BuildArch:      noarch
BuildRequires:  python3-devel

%global _description %{expand:
Graph rewrites and lowering passes that Immich's machine learning service
applies to its CLIP, facial recognition and OCR ONNX models before running
them, plus the shared model constants.}

%description %_description

%package -n     python3-immich-model
Summary:        %{summary}

%description -n python3-immich-model %_description

%prep
%autosetup -p1 -n ml-models-%{commit}

# Allow using default system python
sed -i -e '/^requires-python/s/,<[0-9.]*//' pyproject.toml

# Don't package the CLI
sed -i -e '/^\[project.scripts\]/,/^$/d' pyproject.toml

# Requirement for this ceiling does not apply to the versions packaged
sed -i -e '/safetensors/s/,<[0-9.]*//' pyproject.toml

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%check
%pyproject_check_import -e 'immich_model.cli' -e 'immich_model.onnx.cli' -e 'immich_model.rknn.cli'

%files -n python3-immich-model -f %{pyproject_files}
%license LICENSE

%changelog
* Wed Dec 23 2026 Mat Booth <mat.booth@gmail.com> - 0.2.0^git8bf3fd1-2
- Relax restriction on safetensors version

* Tue Dec 22 2026 Mat Booth <mat.booth@gmail.com> - 0.2.0^20261005git8bf3fd1-1
- Initial package
