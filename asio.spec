%define debug_package %{nil}

Name:		asio
Version:	1.40.0
Release:	1
Summary:	Cross-platform C++ library for network programming

Group:		Development/C
License:	Boost
Source0:	https://github.com/chriskohlhoff/asio/archive/asio-1-40-0/asio-%{version}.tar.gz
Source100:	%{name}.rpmlintrc
URL:		https://think-async.com/Asio/
# Also:
# https://github.com/chriskohlhoff/asio
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	pkgconfig(openssl)
BuildSystem:	autotools

%description
asio is a cross-platform C++ library for network programming that provides
developers with a consistent asynchronous I/O model using a modern C++
approach.

%prep
%autosetup -p1 -n asio-asio-1-40-0
./autogen.sh

# Header-only. The default all target also compiles the examples and tests.
%build
%make_build -C _OMV_rpm_build/include

%install
%make_install -C _OMV_rpm_build/include
install -D -m644 _OMV_rpm_build/asio.pc %{buildroot}%{_datadir}/pkgconfig/asio.pc

%files
%doc README
%license COPYING LICENSE_1_0.txt
%{_includedir}/*.hpp
%{_includedir}/%{name}
%{_datadir}/pkgconfig/asio.pc
