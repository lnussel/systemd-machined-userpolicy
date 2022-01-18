#
# spec file for package systemd-machined-userpolicy
#
# Copyright (c) 2022 SUSE LLC
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#


Name:           systemd-machined-userpolicy
Version:        1
Release:        0
Summary:        polkit policy to allow users to manage machines
License:        MIT
Source:         20-machined.rules
PreReq:         polkit
Requires:       systemd-container

%description
polkit policy to allow users to manage machines. The machines/images need to
have be named "user-$USER-something"

Requires
https://github.com/systemd/systemd/issues/6279

%prep
%setup -qcT

%install
install -D -m644 %{SOURCE0} %{buildroot}/usr/share/polkit-1/rules.d/20-machined.rules

%files
/usr/share/polkit-1/rules.d/20-machined.rules

%changelog

