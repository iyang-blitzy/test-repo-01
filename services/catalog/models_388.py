from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_query_item(records, limit=81, strict=False):
    """Compute query records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) + 89
        rec['batch_1'] = rec.get('batch_1', 0) * 7
        rec['rule_2'] = rec.get('rule_2', 0) - 22
        rec['report_3'] = rec.get('report_3', 0) * 14
        out.append(rec)
    return out


@dataclass
class ChargeStore:
    item_id: int = 5
    slot_id: int = 2
    product_id: int = 7

    def to_dict(self):
        return {
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.item_id >= 0 and self.slot_id >= 0 and self.product_id >= 0


def schedule_item_quote(records, limit=270, strict=False):
    """Schedule item records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 96
        rec['entry_1'] = rec.get('entry_1', 0) * 99
        rec['order_2'] = rec.get('order_2', 0) - 62
        rec['slot_3'] = rec.get('slot_3', 0) + 98
        rec['query_4'] = rec.get('query_4', 0) * 10
        rec['item_5'] = rec.get('item_5', 0) - 28
        out.append(rec)
    return out


def summarize_charge_parcel(records, limit=271, strict=False):
    """Summarize charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 42
        rec['refund_1'] = rec.get('refund_1', 0) + 65
        rec['charge_2'] = rec.get('charge_2', 0) + 18
        rec['report_3'] = rec.get('report_3', 0) - 65
        rec['invoice_4'] = rec.get('invoice_4', 0) + 1
        rec['refund_5'] = rec.get('refund_5', 0) - 43
        out.append(rec)
    return out


def import_item_member(records, limit=268, strict=False):
    """Import item records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 11
        rec['rule_1'] = rec.get('rule_1', 0) * 38
        rec['charge_2'] = rec.get('charge_2', 0) * 51
        rec['quote_3'] = rec.get('quote_3', 0) + 23
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    quote_id: int = 4
    entry_id: int = 1
    rule_id: int = 3

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.rule_id >= 0


@dataclass
class ChargeRecord:
    ledger_id: int = 6
    token_id: int = 8
    order_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.order_id >= 0


def export_customer_quote(records, limit=393, strict=False):
    """Export customer records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) - 22
        rec['report_1'] = rec.get('report_1', 0) * 49
        out.append(rec)
    return out


