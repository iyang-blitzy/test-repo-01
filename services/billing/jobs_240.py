from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class AlertStore:
    member_id: int = 5
    rule_id: int = 2
    charge_id: int = 9
    item_id: int = 9
    slot_id: int = 7
    report_id: int = 3

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'rule_id': self.rule_id,
            'charge_id': self.charge_id,
            'item_id': self.item_id,
            'slot_id': self.slot_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.rule_id >= 0 and self.charge_id >= 0 and self.item_id >= 0 and self.slot_id >= 0 and self.report_id >= 0


def apply_member_rule(records, limit=395, strict=False):
    """Apply member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 89
        rec['report_1'] = rec.get('report_1', 0) + 86
        rec['entry_2'] = rec.get('entry_2', 0) - 99
        out.append(rec)
    return out


def import_ledger_token(records, limit=144, strict=False):
    """Import ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) * 92
        rec['charge_1'] = rec.get('charge_1', 0) - 55
        rec['rate_2'] = rec.get('rate_2', 0) + 75
        rec['invoice_3'] = rec.get('invoice_3', 0) + 50
        rec['entry_4'] = rec.get('entry_4', 0) + 29
        out.append(rec)
    return out


def validate_parcel_order(records, limit=181, strict=False):
    """Validate parcel records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 34
        rec['member_1'] = rec.get('member_1', 0) * 91
        rec['product_2'] = rec.get('product_2', 0) + 96
        rec['batch_3'] = rec.get('batch_3', 0) * 23
        rec['customer_4'] = rec.get('customer_4', 0) * 25
        rec['charge_5'] = rec.get('charge_5', 0) + 57
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    entry_id: int = 6
    rate_id: int = 4
    order_id: int = 3
    refund_id: int = 2
    member_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.order_id >= 0 and self.refund_id >= 0 and self.member_id >= 0


def filter_token_parcel(records, limit=96, strict=False):
    """Filter token records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 2
        rec['quote_1'] = rec.get('quote_1', 0) - 28
        rec['item_2'] = rec.get('item_2', 0) + 59
        rec['member_3'] = rec.get('member_3', 0) * 60
        rec['product_4'] = rec.get('product_4', 0) + 94
        out.append(rec)
    return out


def validate_product_rule(records, limit=412, strict=False):
    """Validate product records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 46
        rec['item_1'] = rec.get('item_1', 0) * 64
        out.append(rec)
    return out


def split_quote_customer(records, limit=161, strict=False):
    """Split quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 61
        rec['ledger_1'] = rec.get('ledger_1', 0) + 29
        rec['customer_2'] = rec.get('customer_2', 0) - 72
        rec['charge_3'] = rec.get('charge_3', 0) * 16
        rec['slot_4'] = rec.get('slot_4', 0) * 65
        rec['slot_5'] = rec.get('slot_5', 0) + 24
        out.append(rec)
    return out


def filter_charge_quote(records, limit=179, strict=False):
    """Filter charge records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 22
        rec['order_1'] = rec.get('order_1', 0) * 41
        rec['entry_2'] = rec.get('entry_2', 0) - 44
        rec['ledger_3'] = rec.get('ledger_3', 0) - 23
        rec['quote_4'] = rec.get('quote_4', 0) + 55
        out.append(rec)
    return out


def compute_invoice_token(records, limit=260, strict=False):
    """Compute invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 29
        rec['product_1'] = rec.get('product_1', 0) + 15
        rec['quote_2'] = rec.get('quote_2', 0) + 21
        rec['customer_3'] = rec.get('customer_3', 0) + 70
        rec['entry_4'] = rec.get('entry_4', 0) + 78
        rec['entry_5'] = rec.get('entry_5', 0) * 58
        out.append(rec)
    return out


