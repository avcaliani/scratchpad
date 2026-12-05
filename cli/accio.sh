#!/usr/bin/env bash
# Accio! This spell summons an object toward the caster.
# Usage 👇
#   bash accio.sh broom --power 3 --verbose

fail() {
    printf 'Error: %s\n' "$1" >&2
    exit 2
}

# Default Values ---------------------------------------------------------
power=1
verbose=false
target_set=false

# Parsing Arguments ------------------------------------------------------
while (($#)); do
    case "$1" in
        -h|--help)
            echo 'In Bash, you have to manually write the help message.'
            exit 0
            ;;
        -v|--verbose)
            verbose=true
            shift
            ;;
        -p|--power)
            (($# >= 2)) || fail "$1 requires a value"
            [[ "$2" =~ ^[1-5]$ ]] || fail "power must be an integer from 1 to 5"
            power="$2"
            shift 2
            ;;
        -*)
            fail "unknown option: $1"
            ;;
        *)
            [[ "$target_set" == false ]] || fail "only one target is allowed"
            target="$1"
            target_set=true
            shift
            ;;
    esac
done

# Manual Validations -----------------------------------------------------
[[ "$target_set" == true ]] || fail "target is required"

# Print Args -------------------------------------------------------------
printf 'Spell...: accio 🧹\n'
printf 'Target..: %s\n' "$target"
printf 'Power...: %s\n' "$power"
printf 'Verbose.: %s\n' "$verbose"
