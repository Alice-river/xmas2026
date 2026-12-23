Name:           xmas2026
Version:        1.0
Release:        1%{?dist}
Summary:        Merry Christmas to all, and to all a good on-call

License:        MIT
URL:            https://github.com/Alice-river/xmas2026
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildArch:      noarch
Requires:       python3

%description
Displays an animated Christmas tree with twinkling lights and falling snow
right below your shell prompt. Press q to get back to work.

%prep
%autosetup

%build

%install
install -Dpm 0755 xmas2026 %{buildroot}%{_bindir}/xmas2026

%files
%license LICENSE
%doc README.md
%{_bindir}/xmas2026

%changelog
* Thu Dec 24 2026 Alice-river - 1.0-1
- Initial package
