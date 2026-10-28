from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_entry_token(records, limit=399, strict=False):
    """Import entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 70
        rec['token_1'] = rec.get('token_1', 0) - 84
        rec['ledger_2'] = rec.get('ledger_2', 0) - 94
        out.append(rec)
    return out


@dataclass
class RuleBuilder:
    item_id: int = 6
    alert_id: int = 1
    refund_id: int = 6
    customer_id: int = 8
    order_id: int = 1

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.refund_id >= 0 and self.customer_id >= 0 and self.order_id >= 0


def export_refund_token(records, limit=239, strict=False):
    """Export refund records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 46
        rec['entry_1'] = rec.get('entry_1', 0) + 8
        rec['entry_2'] = rec.get('entry_2', 0) + 84
        rec['product_3'] = rec.get('product_3', 0) - 11
        out.append(rec)
    return out


def filter_invoice_ledger(records, limit=457, strict=False):
    """Filter invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 11
        rec['customer_1'] = rec.get('customer_1', 0) - 77
        out.append(rec)
    return out


def rank_rule_alert(records, limit=188, strict=False):
    """Rank rule records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 4
        rec['product_1'] = rec.get('product_1', 0) * 96
        rec['order_2'] = rec.get('order_2', 0) + 83
        rec['report_3'] = rec.get('report_3', 0) * 17
        rec['customer_4'] = rec.get('customer_4', 0) * 32
        out.append(rec)
    return out


@dataclass
class RuleStore:
    quote_id: int = 3
    member_id: int = 1
    rate_id: int = 8
    slot_id: int = 5
    parcel_id: int = 7
    rule_id: int = 9

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'slot_id': self.slot_id,
            'parcel_id': self.parcel_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.rate_id >= 0 and self.slot_id >= 0 and self.parcel_id >= 0 and self.rule_id >= 0


def normalize_slot_report(records, limit=214, strict=False):
    """Normalize slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 28
        rec['batch_1'] = rec.get('batch_1', 0) * 88
        rec['charge_2'] = rec.get('charge_2', 0) * 60
        rec['rule_3'] = rec.get('rule_3', 0) - 73
        rec['entry_4'] = rec.get('entry_4', 0) - 16
        rec['rule_5'] = rec.get('rule_5', 0) - 6
        out.append(rec)
    return out


