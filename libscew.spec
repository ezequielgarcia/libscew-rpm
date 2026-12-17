#
# spec file for package libscew
#
# Copyright (c) 2014 SUSE LINUX Products GmbH, Nuernberg, Germany.
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via http://bugs.opensuse.org/
#


Name:           libscew
Version:        1.2.0
Release:        1%{?dist}
Url:            https://nongnu.org/scew/
Summary:        Simple C Expat Wrapper
License:        LGPL-2.1+
Group:          Development/Libraries/C and C++

#Git-Clone:	git://git.savannah.nongnu.org/scew
Source0:        https://github.com/aconchillo/scew/archive/1.2.0.tar.gz
BuildRoot:      %{_tmppath}/scew-%{version}-build
BuildRequires:  expat-devel
BuildRequires:  pkg-config
BuildRequires:  libtool
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  autoconf
BuildRequires:  automake

%description
SCEW provides an easy interface around the Expat XML parser, as well
as a simple interface for creating new XML documents. It provides
functions to load and access XML elements without the need to create
Expat event handling routines.

%package devel
Summary:        Development files for the Simple C Expat Wrapper library
Group:          Development/Libraries/C and C++

%description devel
SCEW provides an easy interface around the Expat XML parser, as well
as a simple interface for creating new XML documents. It provides
functions to load and access XML elements without the need to create
Expat event handling routines.

This subpackage contains the development headers for SCEW.

%prep
%setup -qn scew-%version

%build
[ -f configure ] || ./autogen.sh
# configure forces -Werror; expat 2.8 deprecates the line/column getters error.c calls
export CFLAGS="%{optflags} -Wno-error=deprecated-declarations"
%configure --disable-static
make %{?_smp_mflags}

%install
%make_install
rm -f %{buildroot}/%{_libdir}/libscew.la

%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%files
%defattr(-, root, root)
%{_libdir}/*.so.*

%files devel
%defattr(-, root, root)
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*

%changelog
* Thu Dec 17 2026 ezequiel@vanguardiasur.com.ar
- Bump 1.2.0-1
- Build on Fedora 45: list the toolchain in BuildRequires, do not fail on
  expat deprecation warnings
- Add the dist tag to Release
