%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: node_exporter
Version: 1.13.1
Release: 3%{?dist}
Summary: Prometheus exporter for hardware and OS metrics
License: ASL 2.0
URL:     https://github.com/prometheus/node_exporter

Source0: https://github.com/prometheus/node_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for hardware and OS metrics exposed by *NIX kernels,
written in Go with pluggable metric collectors.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin  -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Dec 12 2026 Ivan Garcia <igarcia@cloudox.org> - 1.13.1-3
- Sign and publish RPMs in a separate job gated by the main-only "release" environment so pull requests can never access the signing key
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.13.1-2
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.13.1-1
- Update to 1.13.1
- Publish RPMs as GitHub release assets instead of copying them over SSH
- [BUGFIX] btrfs: Fix device_unused_bytes wrapping around during shrink #3827
- [BUGFIX] textfile: Fix panic on a metric without HELP after inconsistent help texts #3866
- 1.13.0: The behavior of node_cpu_frequency_hertz has changed; a new flag
  --collector.cpufreq.enable-cpufreq-prefix gives cpufreq a dedicated node_cpufreq_ subsystem
- [CHANGE] netstat: Use procfs parsers for netstat, snmp and snmp6 #3796
- [CHANGE] edac: Fix no data results #3863
- [CHANGE] nvme: Deprecate metric nvme_namespace_capacity_bytes #3899
- [FEATURE] Add tainted collector for /proc/sys/kernel/tainted #3745
- [FEATURE] Add resctrl collector #3797
- [ENHANCEMENT] netstat: Add new FreeBSD metrics #3334
- [ENHANCEMENT] Add chip label to DRM metrics #3572
- [ENHANCEMENT] diskstats: Add device-mapper backing device info metric #3676
- [ENHANCEMENT] textfile: Support UTF-8 metric and label names #3729
- [ENHANCEMENT] ksmd: Add general_profit metric #3778 #3894
- [BUGFIX] edac: Fix printf-style formatting in slog call #3759
- [BUGFIX] fibre_channel: Fix crash when attempting to dereference invalid counters #3573
- [BUGFIX] thermal: Fix collecting Darwin temperatures without CPU power status #3767
- [BUGFIX] fibrechannel: Fix for ppc64le #3769
- [BUGFIX] cpu: Revert dup cpu frequency, add node_cpufreq flag #3795
- [BUGFIX] infiniband: Skip sysfs reads for excluded devices #3824
- [BUGFIX] bcache: Fix btree_read_average_duration_seconds unit #3828
* Thu Jul 23 2026 Ivan Garcia <igarcia@cloudox.org> - 1.12.1-1
- Initial packaging for the 1.12.1 branch
- [BUGFIX] perf: Fix perf profiler flag handling
- [BUGFIX] edac: Fix optional csrow ue_count collection
* Sat Apr 18 2026 Ivan Garcia <igarcia@cloudox.org> - 1.11.1-1
- Initial packaging for the 1.11.1 branch
