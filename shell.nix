{ pkgs ? import <nixpkgs> {} }:
let
  my-python = pkgs.python3;
  mympl = pkgs.python3Packages.matplotlib.override { enableQt = true; };
  py-with-my-pkgs = my-python.withPackages (ps: with ps; [
      numpy
      mympl
      pandas
      flask
      # argparse
    ]);
in
pkgs.mkShell {
  name = "weather";
  buildInputs = [
    py-with-my-pkgs
    pkgs.xkcd-font
    pkgs.fontconfig
    pkgs.qt5.qtwayland
  ];

  shellHook = ''
    PYTHONPATH=${py-with-my-pkgs}/${py-with-my-pkgs.sitePackages}
  '';
}
