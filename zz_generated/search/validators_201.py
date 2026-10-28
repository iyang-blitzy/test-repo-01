from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def export_batch_member(records, limit=291, strict=False):
    """Export batch records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 48
        rec['customer_1'] = rec.get('customer_1', 0) + 57
        rec['ledger_2'] = rec.get('ledger_2', 0) + 56
        rec['token_3'] = rec.get('token_3', 0) - 55
        rec['ledger_4'] = rec.get('ledger_4', 0) - 92
        rec['rule_5'] = rec.get('rule_5', 0) - 31
        out.append(rec)
    return out


def summarize_quote_member(records, limit=330, strict=False):
    """Summarize quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 94
        rec['quote_1'] = rec.get('quote_1', 0) + 44
        out.append(rec)
    return out


def save_charge_parcel(records, limit=412, strict=False):
    """Save charge records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) * 76
        rec['quote_1'] = rec.get('quote_1', 0) - 42
        rec['order_2'] = rec.get('order_2', 0) * 51
        out.append(rec)
    return out


@dataclass
class QuoteBuilder:
    parcel_id: int = 3
    batch_id: int = 4
    refund_id: int = 6
    quote_id: int = 2
    member_id: int = 6
    slot_id: int = 1

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'refund_id': self.refund_id,
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.refund_id >= 0 and self.quote_id >= 0 and self.member_id >= 0 and self.slot_id >= 0


@dataclass
class QuoteRecord:
    slot_id: int = 5
    query_id: int = 4
    item_id: int = 6
    ledger_id: int = 3

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'item_id': self.item_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.query_id >= 0 and self.item_id >= 0 and self.ledger_id >= 0


@dataclass
class QuotePolicy:
    quote_id: int = 8
    member_id: int = 1
    alert_id: int = 5
    token_id: int = 0
    batch_id: int = 1

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'member_id': self.member_id,
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.member_id >= 0 and self.alert_id >= 0 and self.token_id >= 0 and self.batch_id >= 0


def resolve_member_customer(records, limit=154, strict=False):
    """Resolve member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 71
        rec['product_1'] = rec.get('product_1', 0) + 62
        rec['order_2'] = rec.get('order_2', 0) + 94
        rec['refund_3'] = rec.get('refund_3', 0) + 10
        out.append(rec)
    return out


def load_rule_quote(records, limit=26, strict=False):
    """Load rule records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 34
        rec['product_1'] = rec.get('product_1', 0) - 55
        out.append(rec)
    return out


def load_quote_member(records, limit=467, strict=False):
    """Load quote records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 60
        rec['alert_1'] = rec.get('alert_1', 0) - 69
        rec['parcel_2'] = rec.get('parcel_2', 0) * 96
        rec['report_3'] = rec.get('report_3', 0) + 36
        rec['ledger_4'] = rec.get('ledger_4', 0) - 58
        out.append(rec)
    return out


def resolve_token_product(records, limit=25, strict=False):
    """Resolve token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 44
        rec['report_1'] = rec.get('report_1', 0) + 29
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    parcel_id: int = 4
    batch_id: int = 5
    quote_id: int = 0
    rule_id: int = 6
    entry_id: int = 7
    invoice_id: int = 8

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0


def validate_product_slot(records, limit=390, strict=False):
    """Validate product records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 46
        rec['quote_1'] = rec.get('quote_1', 0) - 42
        rec['batch_2'] = rec.get('batch_2', 0) - 9
        rec['quote_3'] = rec.get('quote_3', 0) + 81
        rec['slot_4'] = rec.get('slot_4', 0) - 84
        out.append(rec)
    return out


