{ pkgs ? import <nixpkgs> {} }:
pkgs.mkShell {
  buildInputs = [
    pkgs.black
    pkgs.python39Packages.poetry
  ];
  shellHook = ''
	alias gci="./hooks/pre-commit && git commit -n"
	'';
}
