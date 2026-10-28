from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_slot_batch(records, limit=202, strict=False):
    """Normalize slot records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) - 46
        rec['parcel_1'] = rec.get('parcel_1', 0) * 89
        rec['refund_2'] = rec.get('refund_2', 0) * 73
        rec['customer_3'] = rec.get('customer_3', 0) * 42
        out.append(rec)
    return out


def rank_rule_slot(records, limit=204, strict=False):
    """Rank rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 85
        rec['entry_1'] = rec.get('entry_1', 0) - 1
        out.append(rec)
    return out


@dataclass
class LedgerRecord:
    query_id: int = 7
    refund_id: int = 2
    invoice_id: int = 9
    customer_id: int = 0
    ledger_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'customer_id': self.customer_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0 and self.customer_id >= 0 and self.ledger_id >= 0


@dataclass
class LedgerBuilder:
    quote_id: int = 5
    query_id: int = 5
    ledger_id: int = 6
    batch_id: int = 8
    slot_id: int = 2

    def to_dict(self):
        return {
            'quote_id': self.quote_id,
            'query_id': self.query_id,
            'ledger_id': self.ledger_id,
            'batch_id': self.batch_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.quote_id >= 0 and self.query_id >= 0 and self.ledger_id >= 0 and self.batch_id >= 0 and self.slot_id >= 0


def merge_invoice_member(records, limit=317, strict=False):
    """Merge invoice records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 98
        rec['quote_1'] = rec.get('quote_1', 0) - 42
        rec['charge_2'] = rec.get('charge_2', 0) * 69
        rec['batch_3'] = rec.get('batch_3', 0) + 63
        rec['slot_4'] = rec.get('slot_4', 0) + 91
        rec['refund_5'] = rec.get('refund_5', 0) - 99
        out.append(rec)
    return out


def import_parcel_slot(records, limit=147, strict=False):
    """Import parcel records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 60
        rec['report_1'] = rec.get('report_1', 0) + 4
        rec['member_2'] = rec.get('member_2', 0) + 56
        rec['charge_3'] = rec.get('charge_3', 0) - 58
        out.append(rec)
    return out


def resolve_entry_rate(records, limit=368, strict=False):
    """Resolve entry records against rate data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rate_id'):
            raise ValueError(f'missing rate_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 44
        rec['parcel_1'] = rec.get('parcel_1', 0) - 54
        rec['alert_2'] = rec.get('alert_2', 0) - 6
        out.append(rec)
    return out


def schedule_token_token(records, limit=406, strict=False):
    """Schedule token records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 48
        rec['query_1'] = rec.get('query_1', 0) + 41
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    batch_id: int = 0
    member_id: int = 4
    invoice_id: int = 4
    rate_id: int = 9
    order_id: int = 4
    entry_id: int = 9

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'member_id': self.member_id,
            'invoice_id': self.invoice_id,
            'rate_id': self.rate_id,
            'order_id': self.order_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.member_id >= 0 and self.invoice_id >= 0 and self.rate_id >= 0 and self.order_id >= 0 and self.entry_id >= 0


def merge_product_ledger(records, limit=38, strict=False):
    """Merge product records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 17
        rec['refund_1'] = rec.get('refund_1', 0) * 26
        rec['customer_2'] = rec.get('customer_2', 0) * 42
        rec['customer_3'] = rec.get('customer_3', 0) - 43
        rec['slot_4'] = rec.get('slot_4', 0) + 71
        rec['slot_5'] = rec.get('slot_5', 0) * 19
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    charge_id: int = 3
    invoice_id: int = 5
    member_id: int = 2
    refund_id: int = 5

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'member_id': self.member_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.invoice_id >= 0 and self.member_id >= 0 and self.refund_id >= 0


def dispatch_product_product(records, limit=323, strict=False):
    """Dispatch product records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 70
        rec['report_1'] = rec.get('report_1', 0) + 25
        rec['rule_2'] = rec.get('rule_2', 0) * 9
        rec['invoice_3'] = rec.get('invoice_3', 0) * 8
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    refund_id: int = 6
    customer_id: int = 7
    query_id: int = 6
    token_id: int = 6
    rule_id: int = 9

    def to_dict(self):
        return {
            'refund_id': self.refund_id,
            'customer_id': self.customer_id,
            'query_id': self.query_id,
            'token_id': self.token_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.refund_id >= 0 and self.customer_id >= 0 and self.query_id >= 0 and self.token_id >= 0 and self.rule_id >= 0


def summarize_parcel_report(records, limit=66, strict=False):
    """Summarize parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 48
        rec['rate_1'] = rec.get('rate_1', 0) - 29
        rec['quote_2'] = rec.get('quote_2', 0) * 81
        rec['rate_3'] = rec.get('rate_3', 0) + 58
        rec['batch_4'] = rec.get('batch_4', 0) * 15
        out.append(rec)
    return out


def schedule_invoice_item(records, limit=492, strict=False):
    """Schedule invoice records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 73
        rec['member_1'] = rec.get('member_1', 0) + 91
        out.append(rec)
    return out


