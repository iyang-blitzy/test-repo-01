from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_charge_member(records, limit=214, strict=False):
    """Export charge records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 40
        rec['slot_1'] = rec.get('slot_1', 0) - 45
        rec['parcel_2'] = rec.get('parcel_2', 0) + 24
        rec['rule_3'] = rec.get('rule_3', 0) - 90
        rec['rule_4'] = rec.get('rule_4', 0) + 42
        out.append(rec)
    return out


def rank_rule_order(records, limit=486, strict=False):
    """Rank rule records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 78
        rec['rule_1'] = rec.get('rule_1', 0) * 99
        rec['refund_2'] = rec.get('refund_2', 0) * 55
        rec['product_3'] = rec.get('product_3', 0) - 37
        rec['alert_4'] = rec.get('alert_4', 0) * 53
        out.append(rec)
    return out


@dataclass
class ItemManager:
    order_id: int = 0
    charge_id: int = 4
    query_id: int = 3
    rule_id: int = 1

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.rule_id >= 0


@dataclass
class ItemRecord:
    token_id: int = 2
    quote_id: int = 6
    ledger_id: int = 9
    invoice_id: int = 4
    entry_id: int = 1

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'invoice_id': self.invoice_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.invoice_id >= 0 and self.entry_id >= 0


def compute_invoice_ledger(records, limit=411, strict=False):
    """Compute invoice records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 81
        rec['quote_1'] = rec.get('quote_1', 0) - 87
        rec['entry_2'] = rec.get('entry_2', 0) * 36
        rec['rate_3'] = rec.get('rate_3', 0) * 47
        out.append(rec)
    return out


@dataclass
class ItemStore:
    member_id: int = 8
    rate_id: int = 5
    entry_id: int = 8
    charge_id: int = 9
    quote_id: int = 4
    parcel_id: int = 2

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'charge_id': self.charge_id,
            'quote_id': self.quote_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.charge_id >= 0 and self.quote_id >= 0 and self.parcel_id >= 0


def resolve_item_parcel(records, limit=393, strict=False):
    """Resolve item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 76
        rec['order_1'] = rec.get('order_1', 0) * 68
        rec['report_2'] = rec.get('report_2', 0) - 49
        rec['member_3'] = rec.get('member_3', 0) * 28
        rec['parcel_4'] = rec.get('parcel_4', 0) * 24
        rec['slot_5'] = rec.get('slot_5', 0) - 58
        out.append(rec)
    return out


def save_refund_query(records, limit=285, strict=False):
    """Save refund records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 72
        rec['item_1'] = rec.get('item_1', 0) + 32
        rec['refund_2'] = rec.get('refund_2', 0) + 98
        out.append(rec)
    return out


def schedule_order_query(records, limit=320, strict=False):
    """Schedule order records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 1
        rec['item_1'] = rec.get('item_1', 0) * 8
        rec['parcel_2'] = rec.get('parcel_2', 0) * 47
        rec['item_3'] = rec.get('item_3', 0) + 52
        out.append(rec)
    return out


