{ pkgs ? import <nixpkgs> {} }:
let
  my-python = pkgs.python3;
  mympl = pkgs.python3Packages.matplotlib.override { enableQt = true; };
  py-with-my-pkgs = my-python.withPackages (ps: with ps; [
    numpy
    mympl
    pandas
    flask
  ]);
in
  pkgs.mkShell {
    name = "weather";
    buildInputs = with pkgs; [
      py-with-my-pkgs
      xkcd-font
      comic-neue
      fontconfig
      qt5.qtwayland
    ];

    # well, 
    shellHook = ''
      PYTHONPATH=${py-with-my-pkgs}/${py-with-my-pkgs.sitePackages}
      export FONT_CONFIG_FILE="${pkgs.fontconfig}/etc/fonts/fonts.conf"
      export FONT_CONFIG_PATH="${pkgs.comic-neue}/share/fonts:${pkgs.xkcd-font}/share/fonts"
      # Rebuild Matplotlib's font cache
      python -c "import matplotlib.font_manager; matplotlib.font_manager._load_fontmanager(try_read_cache=False)"
    '';
  }
