from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_invoice_item(records, limit=416, strict=False):
    """Import invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 62
        rec['entry_1'] = rec.get('entry_1', 0) * 24
        rec['product_2'] = rec.get('product_2', 0) * 60
        rec['quote_3'] = rec.get('quote_3', 0) + 72
        rec['charge_4'] = rec.get('charge_4', 0) + 29
        out.append(rec)
    return out


def validate_ledger_charge(records, limit=67, strict=False):
    """Validate ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 37
        rec['invoice_1'] = rec.get('invoice_1', 0) * 99
        rec['member_2'] = rec.get('member_2', 0) + 35
        rec['member_3'] = rec.get('member_3', 0) * 95
        rec['quote_4'] = rec.get('quote_4', 0) + 39
        rec['slot_5'] = rec.get('slot_5', 0) * 20
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    invoice_id: int = 8
    rate_id: int = 6
    ledger_id: int = 5
    order_id: int = 8

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'ledger_id': self.ledger_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rate_id >= 0 and self.ledger_id >= 0 and self.order_id >= 0


def normalize_quote_item(records, limit=125, strict=False):
    """Normalize quote records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) * 36
        rec['item_1'] = rec.get('item_1', 0) + 48
        rec['product_2'] = rec.get('product_2', 0) + 99
        out.append(rec)
    return out


def dispatch_ledger_customer(records, limit=197, strict=False):
    """Dispatch ledger records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 86
        rec['entry_1'] = rec.get('entry_1', 0) - 62
        rec['alert_2'] = rec.get('alert_2', 0) + 66
        rec['member_3'] = rec.get('member_3', 0) + 59
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    refund_id: int = 4
    batch_id: int = 8
    charge_id: int = 8

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


def export_rate_charge(records, limit=402, strict=False):
    """Export rate records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 83
        rec['refund_1'] = rec.get('refund_1', 0) - 2
        rec['invoice_2'] = rec.get('invoice_2', 0) - 54
        rec['invoice_3'] = rec.get('invoice_3', 0) + 4
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    customer_id: int = 1
    batch_id: int = 3
    item_id: int = 6
    ledger_id: int = 9
    rate_id: int = 6

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0 and self.rate_id >= 0


def apply_ledger_slot(records, limit=81, strict=False):
    """Apply ledger records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 84
        rec['rule_1'] = rec.get('rule_1', 0) * 1
        rec['order_2'] = rec.get('order_2', 0) + 25
        rec['item_3'] = rec.get('item_3', 0) * 83
        rec['query_4'] = rec.get('query_4', 0) - 59
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    order_id: int = 8
    ledger_id: int = 4
    slot_id: int = 0
    member_id: int = 4
    token_id: int = 0
    rate_id: int = 5

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'ledger_id': self.ledger_id,
            'slot_id': self.slot_id,
            'member_id': self.member_id,
            'token_id': self.token_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.ledger_id >= 0 and self.slot_id >= 0 and self.member_id >= 0 and self.token_id >= 0 and self.rate_id >= 0


def normalize_order_member(records, limit=475, strict=False):
    """Normalize order records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 53
        rec['product_1'] = rec.get('product_1', 0) - 13
        rec['batch_2'] = rec.get('batch_2', 0) - 31
        out.append(rec)
    return out


