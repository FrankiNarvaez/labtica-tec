{
  description = "Labtica data-analysis env with Python 3.11";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-25.05";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };
        python = pkgs.python311;
        pythonPackages = python.pkgs;
      in {
        devShells.default = pkgs.mkShell {
          buildInputs = [
            python
            pythonPackages.pip
            pythonPackages.venvShellHook
            pythonPackages.mysql-connector
            pythonPackages.python-dotenv
            pythonPackages.pandas
          ];

          # Para crear venv automáticamente al entrar
          venvDir = ".venv";
        };
      });
}

