"""Count possible fourth divisors for a second marked theta intersection."""

import argparse
from pathlib import Path

from verify_theta_specialization import base, extension, extra_norm_check, jac, read_replay, reduce_quotient


def divisor_norm(pair, labels):
    first, second = pair
    if extension.frobenius(first) != first:
        return tuple(
            labels[extension.elliptic_trace(reduce_quotient(first[j:] + first[:j]))]
            for j in range(3)
        )
    return tuple(
        labels[base.elliptic_add(
            reduce_quotient(first[j:] + first[:j]),
            reduce_quotient(second[j:] + second[:j]),
        )]
        for j in range(3)
    )


def partner_norm(norm, shift):
    return tuple(base.plus(value, base.scale(offset, -1))
                 for value, offset in zip(norm, shift, strict=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("replay", type=Path, help="stdout from weil_theta_triple.py")
    parser.add_argument("--claim-control-empty", action="store_true")
    args = parser.parse_args()

    triples = read_replay(args.replay)
    labels = base.elliptic_labels(base.elliptic_points())
    a = (5, 5)
    b = (base.neg(a[0]), base.mul(base.I, a[1]))
    two_a = base.elliptic_add(a, a)
    q = tuple(base.multiples(b, 4)[1:])
    shift = tuple(base.elliptic_add(two_a, coordinate) for coordinate in q)
    q_labels = tuple(labels[coordinate] for coordinate in q)
    shift_labels = tuple(labels[coordinate] for coordinate in shift)

    norms = tuple(divisor_norm(divisors[0], labels) for divisors, _, _ in triples)
    control_targets = tuple(partner_norm(norm, q_labels) for norm in norms)
    control_partners = tuple(divisor_norm(divisors[2], labels) for divisors, _, _ in triples)
    jac.require(control_partners == control_targets, "the six known Q-partners do not match")
    targets = tuple(partner_norm(norm, shift_labels) for norm in norms)

    # Both requests go through the same enumeration of effective degree-two divisors.
    all_counts = extra_norm_check(
        base.fermat_points(jac.FOURTHS), extension.extension_fourths(),
        control_targets + targets, labels,
    )
    control_counts = all_counts[:len(triples)]
    print("Repeated-Q norm counts:", control_counts)
    jac.require(all(control_counts), "the enumeration lost a known Q-partner")
    if args.claim_control_empty:
        jac.require(not any(control_counts), "false emptiness of the repeated-Q control")

    counts = all_counts[len(triples):]
    print("2P+Q in the base-field elliptic coordinates:", shift)
    print("2P+Q norm counts:", counts)
    jac.require(counts == (0,) * len(triples), "the new fourth shift has norm candidates")

    pullback_count = 0
    for j, coordinate in enumerate(shift):
        argument = base.multiples(coordinate, 4)[3]
        fibre = jac.pullback(j, argument)
        jac.require(len(fibre) == 2, "wrong degree for a specialized pullback")
        for point in fibre:
            jac.require(reduce_quotient(point[j:] + point[:j]) == argument,
                        "the new pullback differs from the relative quotient formula")
        pullback_count += len(fibre)
    print("New specialized pullback points, with multiplicity:", pullback_count)


if __name__ == "__main__":
    main()
