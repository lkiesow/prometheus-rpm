%define debug_package %{nil}

%define  uid   matrixalert

Name:          matrix-alertmanager-receiver
Summary:       Send Alertmanager alerts to Matrix rooms
Version:       2026.12.9
Release:       1%{?dist}
License:       GPL-3+

Source0:       https://github.com/metio/%{name}/releases/download/%{version}/%{name}_%{version}_linux_amd64.tar.gz
Source1:       https://raw.githubusercontent.com/lkiesow/prometheus-rpm/master/%{name}.service
Source2:       https://raw.githubusercontent.com/metio/%{name}/%{version}/config.sample.yaml
Source3:       https://raw.githubusercontent.com/metio/%{name}/%{version}/LICENSE
URL:           https://github.com/metio/matrix-alertmanager-receiver
BuildRoot:     %{_tmppath}/%{name}-root

BuildRequires:     systemd
Requires(post):    systemd
Requires(preun):   systemd
Requires(postun):  systemd


%description
Alertmanager client that forwards alerts to a Matrix room.


%prep
%setup -c

%build

%install
rm -rf %{buildroot}

# install binary
# binary name is s.th. like matrix-alertmanager-receiver_v2024.7.3
install -p -D -m 0755 %{name}_v%{version} %{buildroot}%{_bindir}/%{name}

# install unit file
install -p -D -m 0644 \
   %{SOURCE1} \
   %{buildroot}%{_unitdir}/%{name}.service

# install configuration file
install -p -D -m 0644 \
   %{SOURCE2} \
   %{buildroot}%{_sysconfdir}/%{name}.yml

# license
cp %{SOURCE3} .

%clean
rm -rf %{buildroot}


%pre
# Create user if nonexistent
if [ ! $(getent passwd %{uid}) ]; then
	useradd --system %{uid} > /dev/null 2>&1 || :
fi


%post
%systemd_post %{name}.service


%preun
%systemd_preun %{name}.service


%postun
%systemd_postun_with_restart %{name}.service


%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/%{name}.yml
%{_unitdir}/%{name}.service
%license LICENSE


%changelog
* Thu Dec 10 2026 Lars Kiesow <lkiesow@uos.de> - 2026.12.9-1
- Update to 2026.12.9

* Thu Dec 03 2026 Lars Kiesow <lkiesow@uos.de> - 2026.12.3-1
- Update to 2026.12.3

* Thu Sep 24 2026 Lars Kiesow <lkiesow@uos.de> - 2026.9.23-1
- Update to 2026.9.23

* Thu Sep 10 2026 Lars Kiesow <lkiesow@uos.de> - 2026.9.9-1
- Update to 2026.9.9

* Thu Aug 27 2026 Lars Kiesow <lkiesow@uos.de> - 2026.8.26-1
- Update to 2026.8.26

* Thu Aug 06 2026 Lars Kiesow <lkiesow@uos.de> - 2026.8.5-1
- Update to 2026.8.5

* Thu Jul 30 2026 Lars Kiesow <lkiesow@uos.de> - 2026.7.29-1
- Update to 2026.7.29

* Thu Jul 23 2026 Lars Kiesow <lkiesow@uos.de> - 2026.7.22-1
- Update to 2026.7.22

* Thu Jul 16 2026 Lars Kiesow <lkiesow@uos.de> - 2026.7.15-1
- Update to 2026.7.15

* Thu Jul 09 2026 Lars Kiesow <lkiesow@uos.de> - 2026.7.8-1
- Update to 2026.7.8

* Thu Jun 25 2026 Lars Kiesow <lkiesow@uos.de> - 2026.6.24-1
- Update to 2026.6.24

* Thu Jun 18 2026 Lars Kiesow <lkiesow@uos.de> - 2026.6.17-1
- Update to 2026.6.17

* Thu Jun 11 2026 Lars Kiesow <lkiesow@uos.de> - 2026.6.10-1
- Update to 2026.6.10

* Thu Jun 04 2026 Lars Kiesow <lkiesow@uos.de> - 2026.6.3-1
- Update to 2026.6.3

* Thu May 21 2026 Lars Kiesow <lkiesow@uos.de> - 2026.5.20-1
- Update to 2026.5.20

* Thu May 14 2026 Lars Kiesow <lkiesow@uos.de> - 2026.5.13-1
- Update to 2026.5.13

* Thu May 07 2026 Lars Kiesow <lkiesow@uos.de> - 2026.5.6-1
- Update to 2026.5.6

* Thu Apr 30 2026 Lars Kiesow <lkiesow@uos.de> - 2026.4.29-1
- Update to 2026.4.29

* Thu Apr 23 2026 Lars Kiesow <lkiesow@uos.de> - 2026.4.22-1
- Update to 2026.4.22

* Thu Apr 16 2026 Lars Kiesow <lkiesow@uos.de> - 2026.4.15-1
- Update to 2026.4.15

* Thu Apr 02 2026 Lars Kiesow <lkiesow@uos.de> - 2026.4.1-1
- Update to 2026.4.1

* Thu Mar 26 2026 Lars Kiesow <lkiesow@uos.de> - 2026.3.25-1
- Update to 2026.3.25

* Thu Mar 19 2026 Lars Kiesow <lkiesow@uos.de> - 2026.3.18-1
- Update to 2026.3.18

* Thu Mar 12 2026 Lars Kiesow <lkiesow@uos.de> - 2026.3.11-1
- Update to 2026.3.11

* Thu Mar 05 2026 Lars Kiesow <lkiesow@uos.de> - 2026.3.4-1
- Update to 2026.3.4

* Thu Feb 26 2026 Lars Kiesow <lkiesow@uos.de> - 2026.2.25-1
- Update to 2026.2.25

* Thu Feb 19 2026 Lars Kiesow <lkiesow@uos.de> - 2026.2.18-1
- Update to 2026.2.18

* Thu Feb 12 2026 Lars Kiesow <lkiesow@uos.de> - 2026.2.11-1
- Update to 2026.2.11

* Thu Feb 05 2026 Lars Kiesow <lkiesow@uos.de> - 2026.2.4-1
- Update to 2026.2.4

* Sun Feb 01 2026 Lars Kiesow <lkiesow@uos.de> - 2026.1.31-1
- Update to 2026.1.31

* Thu Jan 22 2026 Lars Kiesow <lkiesow@uos.de> - 2026.1.21-1
- Update to 2026.1.21

* Thu Jan 15 2026 Lars Kiesow <lkiesow@uos.de> - 2026.1.14-1
- Update to 2026.1.14

* Thu Dec 25 2025 Lars Kiesow <lkiesow@uos.de> - 2025.12.24-1
- Update to 2025.12.24

* Thu Nov 27 2025 Lars Kiesow <lkiesow@uos.de> - 2025.11.26-1
- Update to 2025.11.26

* Thu Nov 13 2025 Lars Kiesow <lkiesow@uos.de> - 2025.11.12-1
- Update to 2025.11.12

* Thu Nov 06 2025 Lars Kiesow <lkiesow@uos.de> - 2025.11.5-1
- Update to 2025.11.5

* Thu Oct 23 2025 Lars Kiesow <lkiesow@uos.de> - 2025.10.22-1
- Update to 2025.10.22

* Thu Oct 16 2025 Lars Kiesow <lkiesow@uos.de> - 2025.10.15-1
- Update to 2025.10.15

* Thu Sep 25 2025 Lars Kiesow <lkiesow@uos.de> - 2025.9.24-1
- Update to 2025.9.24

* Thu Sep 18 2025 Lars Kiesow <lkiesow@uos.de> - 2025.9.17-1
- Update to 2025.9.17

* Thu Sep 11 2025 Lars Kiesow <lkiesow@uos.de> - 2025.9.10-1
- Update to 2025.9.10

* Thu Sep 04 2025 Lars Kiesow <lkiesow@uos.de> - 2025.9.3-1
- Update to 2025.9.3

* Thu Aug 28 2025 Lars Kiesow <lkiesow@uos.de> - 2025.8.27-1
- Update to 2025.8.27

* Thu Aug 21 2025 Lars Kiesow <lkiesow@uos.de> - 2025.8.20-1
- Update to 2025.8.20

* Thu Aug 07 2025 Lars Kiesow <lkiesow@uos.de> - 2025.8.6-1
- Update to 2025.8.6

* Thu Jul 31 2025 Lars Kiesow <lkiesow@uos.de> - 2025.7.30-1
- Update to 2025.7.30

* Thu Jul 24 2025 Lars Kiesow <lkiesow@uos.de> - 2025.7.23-1
- Update to 2025.7.23

* Thu Jul 03 2025 Lars Kiesow <lkiesow@uos.de> - 2025.7.2-1
- Update to 2025.7.2

* Thu Jun 26 2025 Lars Kiesow <lkiesow@uos.de> - 2025.6.25-1
- Update to 2025.6.25

* Thu May 22 2025 Lars Kiesow <lkiesow@uos.de> - 2025.5.21-1
- Update to 2025.5.21

* Thu Apr 24 2025 Lars Kiesow <lkiesow@uos.de> - 2025.4.23-1
- Update to 2025.4.23

* Thu Apr 17 2025 Lars Kiesow <lkiesow@uos.de> - 2025.4.16-1
- Update to 2025.4.16

* Thu Mar 27 2025 Lars Kiesow <lkiesow@uos.de> - 2025.3.26-1
- Update to 2025.3.26

* Thu Mar 20 2025 Lars Kiesow <lkiesow@uos.de> - 2025.3.19-1
- Update to 2025.3.19

* Thu Mar 13 2025 Lars Kiesow <lkiesow@uos.de> - 2025.3.12-1
- Update to 2025.3.12

* Thu Mar 06 2025 Lars Kiesow <lkiesow@uos.de> - 2025.3.5-1
- Update to 2025.3.5

* Thu Feb 27 2025 Lars Kiesow <lkiesow@uos.de> - 2025.2.26-1
- Update to 2025.2.26

* Thu Feb 20 2025 Lars Kiesow <lkiesow@uos.de> - 2025.2.19-1
- Update to 2025.2.19

* Thu Feb 13 2025 Lars Kiesow <lkiesow@uos.de> - 2025.2.12-1
- Update to 2025.2.12

* Mon Feb 10 2025 Lars Kiesow <lkiesow@uos.de> - 2025.2.9-1
- Update to 2025.2.9

* Thu Dec 19 2024 Lars Kiesow <lkiesow@uos.de> - 2024.12.18-1
- Update to 2024.12.18

* Thu Dec 12 2024 Lars Kiesow <lkiesow@uos.de> - 2024.12.11-1
- Update to 2024.12.11

* Thu Nov 28 2024 Lars Kiesow <lkiesow@uos.de> - 2024.11.27-1
- Update to 2024.11.27

* Thu Nov 21 2024 Lars Kiesow <lkiesow@uos.de> - 2024.11.20-1
- Update to 2024.11.20

* Thu Oct 31 2024 Lars Kiesow <lkiesow@uos.de> - 2024.10.30-1
- Update to 2024.10.30

* Thu Oct 24 2024 Lars Kiesow <lkiesow@uos.de> - 2024.10.23-1
- Update to 2024.10.23

* Thu Oct 17 2024 Lars Kiesow <lkiesow@uos.de> - 2024.10.16-1
- Update to 2024.10.16

* Thu Oct 03 2024 Lars Kiesow <lkiesow@uos.de> - 2024.10.2-1
- Update to 2024.10.2

* Thu Sep 19 2024 Lars Kiesow <lkiesow@uos.de> - 2024.9.18-1
- Update to 2024.9.18

* Thu Sep 12 2024 Lars Kiesow <lkiesow@uos.de> - 2024.9.11-1
- Update to 2024.9.11

* Thu Sep 05 2024 Lars Kiesow <lkiesow@uos.de> - 2024.9.4-1
- Update to 2024.9.4

* Thu Aug 29 2024 Lars Kiesow <lkiesow@uos.de> - 2024.8.28-1
- Update to 2024.8.28

* Thu Aug 22 2024 Lars Kiesow <lkiesow@uos.de> - 2024.8.21-1
- Update to 2024.8.21

* Fri Aug  2 2024 Lars Kiesow <lkiesow@uos.de> - 2024.7.3-1
- Initial build
