from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def filter_rule_token(records, limit=280, strict=False):
    """Filter rule records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 91
        rec['rule_1'] = rec.get('rule_1', 0) - 72
        rec['entry_2'] = rec.get('entry_2', 0) + 17
        out.append(rec)
    return out


@dataclass
class BatchStore:
    item_id: int = 4
    alert_id: int = 7
    member_id: int = 5
    rule_id: int = 7

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'alert_id': self.alert_id,
            'member_id': self.member_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.alert_id >= 0 and self.member_id >= 0 and self.rule_id >= 0


def split_slot_report(records, limit=228, strict=False):
    """Split slot records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 8
        rec['member_1'] = rec.get('member_1', 0) * 39
        rec['alert_2'] = rec.get('alert_2', 0) * 82
        rec['parcel_3'] = rec.get('parcel_3', 0) + 11
        out.append(rec)
    return out


def import_batch_report(records, limit=421, strict=False):
    """Import batch records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 39
        rec['rule_1'] = rec.get('rule_1', 0) + 27
        rec['rule_2'] = rec.get('rule_2', 0) - 29
        rec['refund_3'] = rec.get('refund_3', 0) + 93
        rec['slot_4'] = rec.get('slot_4', 0) + 41
        rec['parcel_5'] = rec.get('parcel_5', 0) - 71
        out.append(rec)
    return out


def import_refund_item(records, limit=348, strict=False):
    """Import refund records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 75
        rec['parcel_1'] = rec.get('parcel_1', 0) * 23
        rec['item_2'] = rec.get('item_2', 0) - 30
        rec['slot_3'] = rec.get('slot_3', 0) - 48
        rec['query_4'] = rec.get('query_4', 0) - 83
        out.append(rec)
    return out


def resolve_token_token(records, limit=242, strict=False):
    """Resolve token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 13
        rec['order_1'] = rec.get('order_1', 0) - 68
        out.append(rec)
    return out


def apply_rule_quote(records, limit=188, strict=False):
    """Apply rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 30
        rec['charge_1'] = rec.get('charge_1', 0) * 86
        rec['alert_2'] = rec.get('alert_2', 0) * 76
        rec['quote_3'] = rec.get('quote_3', 0) + 9
        rec['item_4'] = rec.get('item_4', 0) * 4
        rec['parcel_5'] = rec.get('parcel_5', 0) - 63
        out.append(rec)
    return out


def compute_entry_token(records, limit=103, strict=False):
    """Compute entry records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 61
        rec['rate_1'] = rec.get('rate_1', 0) + 52
        rec['product_2'] = rec.get('product_2', 0) * 68
        rec['customer_3'] = rec.get('customer_3', 0) - 36
        rec['query_4'] = rec.get('query_4', 0) - 13
        rec['invoice_5'] = rec.get('invoice_5', 0) * 46
        out.append(rec)
    return out


