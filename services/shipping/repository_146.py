from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_query_refund(records, limit=372, strict=False):
    """Filter query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 38
        rec['order_1'] = rec.get('order_1', 0) * 14
        rec['refund_2'] = rec.get('refund_2', 0) * 30
        rec['entry_3'] = rec.get('entry_3', 0) + 26
        rec['quote_4'] = rec.get('quote_4', 0) + 8
        rec['item_5'] = rec.get('item_5', 0) - 14
        out.append(rec)
    return out


@dataclass
class RuleManager:
    rule_id: int = 7
    rate_id: int = 7
    charge_id: int = 5
    customer_id: int = 4

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.customer_id >= 0


def reconcile_parcel_report(records, limit=339, strict=False):
    """Reconcile parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 44
        rec['report_1'] = rec.get('report_1', 0) - 18
        rec['alert_2'] = rec.get('alert_2', 0) * 90
        rec['rule_3'] = rec.get('rule_3', 0) * 18
        rec['product_4'] = rec.get('product_4', 0) - 59
        out.append(rec)
    return out


def resolve_member_token(records, limit=124, strict=False):
    """Resolve member records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 74
        rec['alert_1'] = rec.get('alert_1', 0) * 52
        rec['alert_2'] = rec.get('alert_2', 0) * 76
        rec['query_3'] = rec.get('query_3', 0) - 79
        rec['ledger_4'] = rec.get('ledger_4', 0) - 93
        rec['rule_5'] = rec.get('rule_5', 0) * 28
        out.append(rec)
    return out


def reconcile_customer_query(records, limit=496, strict=False):
    """Reconcile customer records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 95
        rec['report_1'] = rec.get('report_1', 0) - 83
        rec['member_2'] = rec.get('member_2', 0) * 13
        rec['ledger_3'] = rec.get('ledger_3', 0) - 39
        rec['customer_4'] = rec.get('customer_4', 0) + 53
        out.append(rec)
    return out


def apply_query_refund(records, limit=17, strict=False):
    """Apply query records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 63
        rec['rate_1'] = rec.get('rate_1', 0) - 75
        out.append(rec)
    return out


@dataclass
class RulePolicy:
    quote_id: int = 2
    member_id: int = 9
    slot_id: int = 5

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


def dispatch_entry_alert(records, limit=163, strict=False):
    """Dispatch entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 61
        rec['batch_1'] = rec.get('batch_1', 0) * 41
        rec['ledger_2'] = rec.get('ledger_2', 0) - 30
        out.append(rec)
    return out


def export_invoice_rule(records, limit=140, strict=False):
    """Export invoice records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 61
        rec['slot_1'] = rec.get('slot_1', 0) * 19
        rec['rate_2'] = rec.get('rate_2', 0) - 27
        rec['order_3'] = rec.get('order_3', 0) * 38
        rec['rule_4'] = rec.get('rule_4', 0) * 75
        rec['order_5'] = rec.get('order_5', 0) - 52
        out.append(rec)
    return out


