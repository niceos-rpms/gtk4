%global glib2_version 2.84.0
%global pango_version 1.56.0
%global cairo_version 1.18.0
%global gdk_pixbuf_version 2.30.0
%global gstreamer_version 1.24.0
%global harfbuzz_version 8.4
%global wayland_protocols_version 1.31
%global wayland_version 1.21.0
%global epoxy_version 1.4

%global bin_version 4.0.0

# Фильтруем Provides для приватных модулей
%global __provides_exclude_from ^%{_libdir}/gtk-4.0

Name:           gtk4
Version:        4.18.6
Release:        1%{?dist}
Summary:        GTK graphical user interface library / Графическая библиотека интерфейса GTK
License:        LGPL-2.0-or-later AND LGPL-2.1-or-later AND Apache-2.0 AND CC0-1.0 AND MIT AND MIT-open-group AND HPND-sell-variant AND GPL-2.0-or-later AND GPL-3.0-or-later AND OFL-1.1
URL:            https://www.gtk.org
Source0:        https://download.gnome.org/sources/gtk/4.18/gtk-%{version}.tar.xz

Packager:       ООО "НАЙС СОФТ ГРУПП" 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://niceos.ru/package/%{name}

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  meson
BuildRequires:  gi-docgen
BuildRequires:  glslc
BuildRequires:  python3-gobject-introspection
BuildRequires:  desktop-file-utils
BuildRequires:  cups-devel
BuildRequires:  docbook-style-xsl
BuildRequires:  /usr/bin/appstream-util
BuildRequires:  /usr/bin/rst2man

BuildRequires:  pkgconfig(avahi-gobject)
BuildRequires:  pkgconfig(cairo) >= %{cairo_version}
BuildRequires:  pkgconfig(cairo-gobject) >= %{cairo_version}
BuildRequires:  pkgconfig(colord)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0) >= %{gdk_pixbuf_version}
BuildRequires:  pkgconfig(glib-2.0) >= %{glib2_version}
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(graphene-gobject-1.0)
BuildRequires:  pkgconfig(gstreamer-player-1.0) >= %{gstreamer_version}
BuildRequires:  pkgconfig(harfbuzz) >= %{harfbuzz_version}
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(pango) >= %{pango_version}
# BuildRequires:  pkgconfig(sysprof-capture-4)
BuildRequires:  pkgconfig(tracker-sparql-3.0)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(wayland-client) >= %{wayland_version}
BuildRequires:  pkgconfig(wayland-cursor) >= %{wayland_version}
BuildRequires:  pkgconfig(wayland-egl) >= %{wayland_version}
BuildRequires:  pkgconfig(wayland-protocols) >= %{wayland_protocols_version}
BuildRequires:  pkgconfig(xcomposite)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(xinerama)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xrender)

# Иконки и кэш иконок
Requires:       adwaita-icon-theme
Requires:       hicolor-icon-theme
Requires:       gtk-update-icon-cache
Requires:       shared-mime-info

Requires:       cairo%{?_isa} >= %{cairo_version}
Requires:       cairo-gobject%{?_isa} >= %{cairo_version}
Requires:       glib2%{?_isa} >= %{glib2_version}
Requires:       harfbuzz%{?_isa} >= %{harfbuzz_version}
Requires:       libepoxy%{?_isa} >= %{epoxy_version}
Requires:       gstreamer1-plugins-bad-free-libs%{?_isa} >= %{gstreamer_version}
Requires:       libwayland-client%{?_isa} >= %{wayland_version}
Requires:       libwayland-cursor%{?_isa} >= %{wayland_version}
Requires:       pango%{?_isa} >= %{pango_version}

%description
GTK is a multi-platform toolkit for creating graphical user interfaces.
Offering a complete set of widgets, GTK is suitable for projects ranging from
small one-off tools to complete application suites.

This package contains version 4 of GTK.

%description -l ru
GTK — кроссплатформенный набор инструментов для создания графического
пользовательского интерфейса. Он предоставляет полный набор виджетов и
подходит как для небольших утилит, так и для крупных приложений.

Этот пакет содержит версию 4 GTK.

%package devel
Summary:        Development files for GTK / Файлы для разработки GTK
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
This package contains the libraries and header files needed for writing
applications with version 4 of the GTK widget toolkit.

%description -l ru devel
Пакет содержит библиотеки и заголовочные файлы, необходимые для разработки
приложений на базе GTK 4.

%package devel-docs
Summary:        Developer documentation for GTK / Документация для разработчиков GTK
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}

%description devel-docs
This package contains developer documentation for version 4 of the GTK widget
toolkit.

%description -l ru devel-docs
Пакет содержит документацию для разработчиков по GTK 4.

%package devel-tools
Summary:        Developer tools for GTK / Инструменты разработчика GTK
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel-tools
This package contains helpful applications for developers using GTK.

%description -l ru devel-tools
Пакет содержит вспомогательные приложения для разработчиков, использующих GTK.

%prep
%autosetup -p1 -n gtk-%{version}

%build
export CFLAGS='-std=c11 -fno-strict-aliasing -DG_DISABLE_CAST_CHECKS -DG_DISABLE_ASSERT %{optflags}'
%meson \
    -Dsysprof=disabled \
    -Dtracker=enabled \
    -Dcolord=enabled \
    -Ddocumentation=true \
    -Dbroadway-backend=true \
    -Dintrospection=enabled \
    -Dman-pages=true \
    -Dbuild-testsuite=false \
    -Dbuild-tests=false \
    -Dbuild-examples=false

%meson_build

%install
%meson_install
%find_lang gtk40

mkdir -p %{buildroot}%{_sysconfdir}/gtk-4.0
mkdir -p %{buildroot}%{_libdir}/gtk-4.0/modules

%check
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/*.xml
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop

%files -f gtk40.lang
%license COPYING
%doc AUTHORS NEWS README.md
%{_bindir}/gtk4-launch
%{_bindir}/gtk4-update-icon-cache
%{_libdir}/libgtk-4.so.1{,.*}
%dir %{_libdir}/gtk-4.0
%{_libdir}/gtk-4.0/modules
%{_libdir}/girepository-1.0/
%{_mandir}/man1/gtk4-launch.1*
%{_mandir}/man1/gtk4-update-icon-cache.1*
%{_datadir}/glib-2.0/schemas/org.gtk.gtk4.Inspector.gschema.xml
%{_datadir}/glib-2.0/schemas/org.gtk.gtk4.Settings.ColorChooser.gschema.xml
%{_datadir}/glib-2.0/schemas/org.gtk.gtk4.Settings.Debug.gschema.xml
%{_datadir}/glib-2.0/schemas/org.gtk.gtk4.Settings.EmojiChooser.gschema.xml
%{_datadir}/glib-2.0/schemas/org.gtk.gtk4.Settings.FileChooser.gschema.xml
%dir %{_datadir}/gtk-4.0
%{_datadir}/gtk-4.0/emoji/
%dir %{_libdir}/gtk-4.0/%{bin_version}
%{_libdir}/gtk-4.0/%{bin_version}/media/*.so
%{_libdir}/gtk-4.0/%{bin_version}/printbackends/*.so


%files devel
%{_libdir}/libgtk-4.so
%{_includedir}/*
%{_libdir}/pkgconfig/*
%{_bindir}/gtk4-builder-tool
%{_bindir}/gtk4-encode-symbolic-svg
%{_bindir}/gtk4-path-tool
%{_bindir}/gtk4-query-settings
# %{_datadir}/bash-completion/completions/gtk4-builder-tool
%{_datadir}/gettext/
%dir %{_datadir}/gir-1.0
%{_datadir}/gir-1.0/
%{_datadir}/gtk-4.0/gtk4builder.rng
%{_datadir}/gtk-4.0/valgrind/
%{_mandir}/man1/gtk4-builder-tool.1*
%{_mandir}/man1/gtk4-encode-symbolic-svg.1*
%{_mandir}/man1/gtk4-path-tool.1*
%{_mandir}/man1/gtk4-query-settings.1*
%{_mandir}/man1/gtk4-broadwayd.1.gz

%files devel-docs
%{_datadir}/doc/gdk4/
%{_datadir}/doc/gdk4-wayland/
%{_datadir}/doc/gdk4-x11/
%{_datadir}/doc/gsk4/
%{_datadir}/doc/gtk4/

%files devel-tools
%{_bindir}/gtk4-demo
%{_bindir}/gtk4-demo-application
# %{_bindir}/gtk4-icon-editor
%{_bindir}/gtk4-image-tool
%{_bindir}/gtk4-node-editor
%{_bindir}/gtk4-print-editor
%{_bindir}/gtk4-rendernode-tool
%{_bindir}/gtk4-widget-factory
%{_bindir}/gtk4-broadwayd
%{_datadir}/applications/org.gtk.gtk4.NodeEditor.desktop
%{_datadir}/applications/org.gtk.Demo4.desktop
%{_datadir}/applications/org.gtk.PrintEditor4.desktop
# %{_datadir}/applications/org.gtk.Shaper.desktop
%{_datadir}/applications/org.gtk.WidgetFactory4.desktop
# %{_datadir}/bash-completion/completions/gtk4-demo
# %{_datadir}/bash-completion/completions/gtk4-image-tool
# %{_datadir}/bash-completion/completions/gtk4-node-editor
# %{_datadir}/bash-completion/completions/gtk4-path-tool
# %{_datadir}/bash-completion/completions/gtk4-print-editor
# %{_datadir}/bash-completion/completions/gtk4-rendernode-tool
# %{_datadir}/bash-completion/completions/gtk4-widget-factory
%{_datadir}/icons/hicolor/*/apps/org.gtk.gtk4.NodeEditor*.svg
%{_datadir}/icons/hicolor/*/apps/org.gtk.Demo4*.svg
%{_datadir}/icons/hicolor/*/apps/org.gtk.PrintEditor4*.svg
# %{_datadir}/icons/hicolor/*/apps/org.gtk.Shaper*.svg
%{_datadir}/icons/hicolor/*/apps/org.gtk.WidgetFactory4*.svg
%{_datadir}/glib-2.0/schemas/org.gtk.Demo4.gschema.xml
%{_metainfodir}/org.gtk.gtk4.NodeEditor.appdata.xml
%{_metainfodir}/org.gtk.Demo4.appdata.xml
%{_metainfodir}/org.gtk.PrintEditor4.appdata.xml
%{_metainfodir}/org.gtk.WidgetFactory4.appdata.xml
%{_mandir}/man1/gtk4-demo.1*
%{_mandir}/man1/gtk4-demo-application.1*
%{_mandir}/man1/gtk4-image-tool.1*
%{_mandir}/man1/gtk4-node-editor.1*
%{_mandir}/man1/gtk4-rendernode-tool.1*
%{_mandir}/man1/gtk4-widget-factory.1*

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 4.18.6-1
- Первая сборка для НАЙС.ОС
