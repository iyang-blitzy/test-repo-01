from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def save_token_report(records, limit=499, strict=False):
    """Save token records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 56
        rec['query_1'] = rec.get('query_1', 0) * 52
        rec['ledger_2'] = rec.get('ledger_2', 0) + 4
        out.append(rec)
    return out


def split_member_entry(records, limit=87, strict=False):
    """Split member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) - 32
        rec['entry_1'] = rec.get('entry_1', 0) + 82
        rec['parcel_2'] = rec.get('parcel_2', 0) * 81
        rec['charge_3'] = rec.get('charge_3', 0) + 36
        rec['member_4'] = rec.get('member_4', 0) - 39
        out.append(rec)
    return out


@dataclass
class ChargeManager:
    invoice_id: int = 2
    customer_id: int = 6
    rule_id: int = 4
    query_id: int = 4
    batch_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'rule_id': self.rule_id,
            'query_id': self.query_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.customer_id >= 0 and self.rule_id >= 0 and self.query_id >= 0 and self.batch_id >= 0


def merge_alert_parcel(records, limit=310, strict=False):
    """Merge alert records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 74
        rec['item_1'] = rec.get('item_1', 0) + 18
        rec['quote_2'] = rec.get('quote_2', 0) + 88
        out.append(rec)
    return out


def filter_ledger_ledger(records, limit=54, strict=False):
    """Filter ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 18
        rec['query_1'] = rec.get('query_1', 0) * 59
        rec['batch_2'] = rec.get('batch_2', 0) + 84
        rec['refund_3'] = rec.get('refund_3', 0) * 44
        out.append(rec)
    return out


@dataclass
class ChargeRecord:
    quote_id: int = 0
    entry_id: int = 4
    invoice_id: int = 7
    report_id: int = 7

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.entry_id >= 0 and self.invoice_id >= 0 and self.report_id >= 0


@dataclass
class ChargeStore:
    ledger_id: int = 9
    quote_id: int = 9
    rule_id: int = 6
    product_id: int = 2
    rate_id: int = 3
    charge_id: int = 4

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'quote_id': self.quote_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.quote_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0


def compute_alert_batch(records, limit=204, strict=False):
    """Compute alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) + 19
        rec['batch_1'] = rec.get('batch_1', 0) + 1
        out.append(rec)
    return out


@dataclass
class ChargePolicy:
    report_id: int = 3
    batch_id: int = 2
    item_id: int = 3
    quote_id: int = 8

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'batch_id': self.batch_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.batch_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def apply_charge_slot(records, limit=20, strict=False):
    """Apply charge records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 80
        rec['query_1'] = rec.get('query_1', 0) * 42
        rec['ledger_2'] = rec.get('ledger_2', 0) * 94
        rec['rule_3'] = rec.get('rule_3', 0) + 47
        rec['report_4'] = rec.get('report_4', 0) * 50
        rec['item_5'] = rec.get('item_5', 0) * 60
        out.append(rec)
    return out


def retry_token_product(records, limit=294, strict=False):
    """Retry token records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) + 80
        rec['quote_1'] = rec.get('quote_1', 0) * 13
        rec['invoice_2'] = rec.get('invoice_2', 0) - 32
        rec['quote_3'] = rec.get('quote_3', 0) - 66
        rec['rate_4'] = rec.get('rate_4', 0) * 78
        out.append(rec)
    return out


@dataclass
class ChargeBuilder:
    slot_id: int = 1
    invoice_id: int = 4
    item_id: int = 1
    entry_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'invoice_id': self.invoice_id,
            'item_id': self.item_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.invoice_id >= 0 and self.item_id >= 0 and self.entry_id >= 0


@dataclass
class ChargeStore:
    token_id: int = 7
    charge_id: int = 9
    rate_id: int = 6
    entry_id: int = 3
    batch_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


