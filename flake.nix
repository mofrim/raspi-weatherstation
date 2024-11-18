{
  description = "my project description";

  inputs.flake-utils.url = "github:numtide/flake-utils";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.05";

  outputs = { self, nixpkgs, flake-utils }:
  flake-utils.lib.eachDefaultSystem
  (system:
  let
    # pkgs = nixpkgs.legacyPackages.${system};
    pkgs = import nixpkgs { system = "x86_64-linux"; config.allowUnfree = true; };
    allowUnfree = true;
  in
  {
    devShells.default = import ./shell.nix { inherit pkgs; };
  }
  );
}
