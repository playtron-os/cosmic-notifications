Name:           cosmic-notifications
Epoch:          1
Version:        0.1.0
Release:        1%{?dist}
Summary:        COSMIC Notifications daemon (Playtron fork)

License:        GPL-3.0-only
URL:            https://github.com/pop-os/cosmic-notifications
Source0:        %{name}-%{_arch}.tar.gz

# No BuildRequires - binary is pre-built

Requires:       dbus

# Override the upstream cosmic-notifications
Provides:       cosmic-notifications = %{epoch}:%{version}-%{release}
Obsoletes:      cosmic-notifications < %{epoch}:%{version}

%description
Notifications daemon for the COSMIC desktop environment.
This is the Playtron fork with matching cosmic-notifications-util version
for socket FD communication with cosmic-session.

%prep
%autosetup -n %{name} -p1

%build

%install
install -Dm0755 "usr/bin/cosmic-notifications" "%{buildroot}%{_bindir}/cosmic-notifications"
install -Dm0644 "usr/share/applications/com.system76.CosmicNotifications.desktop" "%{buildroot}%{_datadir}/applications/com.system76.CosmicNotifications.desktop"
install -Dm0644 "usr/share/icons/hicolor/scalable/apps/com.system76.CosmicNotifications.svg" "%{buildroot}%{_datadir}/icons/hicolor/scalable/apps/com.system76.CosmicNotifications.svg"
install -Dm0644 "usr/share/metainfo/com.system76.CosmicNotifications.metainfo.xml" "%{buildroot}%{_datadir}/metainfo/com.system76.CosmicNotifications.metainfo.xml"
install -Dm0644 "usr/share/licenses/cosmic-notifications/LICENSE.md" "%{buildroot}%{_datadir}/licenses/cosmic-notifications/LICENSE.md"

%files
%license %{_datadir}/licenses/cosmic-notifications/LICENSE.md
%{_bindir}/cosmic-notifications
%{_datadir}/applications/com.system76.CosmicNotifications.desktop
%{_datadir}/icons/hicolor/scalable/apps/com.system76.CosmicNotifications.svg
%{_datadir}/metainfo/com.system76.CosmicNotifications.metainfo.xml

%changelog
* Mon Jan 20 2026 Playtron <dev@playtron.one> - 1.0.2-1
- Initial RPM package for Playtron fork
- Matching cosmic-notifications-util version for socket FD communication
