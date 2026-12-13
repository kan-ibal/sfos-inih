Name:           inih
Version:        63
Release:        1
Summary:        Simple .INI file parser in C
License:        BSD-3-Clause
URL:            https://github.com/benhoyt/inih
Source0:        %{url}/archive/refs/tags/r%{version}.tar.gz#/%{name}-r%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  ninja
BuildRequires:  pkgconfig

%description
inih (INI Not Invented Here) is a simple .INI file parser written in C.
It is small and portable, making it suitable for embedded systems and
resource-constrained environments, and includes the INIReader C++ wrapper.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains header files, pkg-config metadata,
and linker symlinks for developing applications that use %{name} and
INIReader.

%global _vpath_builddir %{_target_platform}

%prep
%autosetup -n %{name}-r%{version}

%build
export CFLAGS="%{optflags}"
export CXXFLAGS="%{optflags}"
if [ -f meson.build ]; then
    %meson \
        -Ddefault_library=shared \
        -Ddistro_install=true \
        -Dwith_INIReader=true
elif [ -f "%{_sourcedir}/../meson.build" ]; then
    [ -f "%{_vpath_builddir}/build.ninja" ] || rm -rf "%{_vpath_builddir}"
    meson setup "%{_sourcedir}/.." "%{_vpath_builddir}" \
        --buildtype=plain \
        --prefix=%{_prefix} \
        --libdir=%{_libdir} \
        --libexecdir=%{_libexecdir} \
        --bindir=%{_bindir} \
        --sbindir=%{_sbindir} \
        --includedir=%{_includedir} \
        --datadir=%{_datadir} \
        --mandir=%{_mandir} \
        --infodir=%{_infodir} \
        --sysconfdir=%{_sysconfdir} \
        --localstatedir=%{_localstatedir} \
        --sharedstatedir=%{_sharedstatedir} \
        -Ddefault_library=shared \
        -Ddistro_install=true \
        -Dwith_INIReader=true
else
    echo "ERROR: meson.build not found in . or %{_sourcedir}/.." >&2
    exit 1
fi
%meson_build

%install
%meson_install
if [ ! -f LICENSE.txt ] && [ -f "%{_sourcedir}/../LICENSE.txt" ]; then
    cp -p "%{_sourcedir}/../LICENSE.txt" LICENSE.txt
fi

%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%license LICENSE.txt
%{_libdir}/libinih.so.0*
%{_libdir}/libINIReader.so.0*

%files devel
%{_includedir}/ini.h
%{_includedir}/INIReader.h
%{_libdir}/libinih.so
%{_libdir}/libINIReader.so
%{_libdir}/pkgconfig/inih.pc
%{_libdir}/pkgconfig/INIReader.pc

%changelog
* Sat Dec 12 2026 Packager <kan-ibal@users.noreply.github.com> - r63.1
- Initial Sailfish OS package for inih r63 (armv7hl and aarch64)
