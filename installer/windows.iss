#ifndef AppVersion
  #error AppVersion required
#endif
[Setup]
AppId=VoiceBloomDesktop
AppName=Voice Bloom
AppVersion={#AppVersion}
AppPublisher=VoiceBloom
DefaultDirName={localappdata}\Programs\Voice Bloom
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
DisableProgramGroupPage=yes
UninstallDisplayIcon={app}\Voice Bloom.exe
OutputBaseFilename=Voice-Bloom-Windows-Setup-x64
Compression=lzma2
WizardStyle=modern
[Files]
Source: "payload\Voice Bloom.exe"; DestDir: "{app}"; Flags: ignoreversion
[Icons]
Name: "{userprograms}\Voice Bloom"; Filename: "{app}\Voice Bloom.exe"
[Run]
Filename: "{app}\Voice Bloom.exe"; Description: "Open Voice Bloom"; Flags: nowait postinstall skipifsilent
