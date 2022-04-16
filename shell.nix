{ pkgs ? import <nixpkgs> {} }:
pkgs.mkShell {
  buildInputs = [
    pkgs.black
    pkgs.python39Packages.poetry
    pkgs.python39Packages.numpy
    pkgs.python39Packages.pandas
  ];
  shellHook = ''
	alias gci="./hooks/pre-commit && git commit -n"
	'';
}
