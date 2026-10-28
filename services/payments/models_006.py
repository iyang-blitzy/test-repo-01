from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_slot_member(records, limit=50, strict=False):
    """Schedule slot records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 64
        rec['customer_1'] = rec.get('customer_1', 0) + 34
        out.append(rec)
    return out


@dataclass
class LedgerPolicy:
    invoice_id: int = 3
    report_id: int = 0
    customer_id: int = 6
    item_id: int = 5

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'report_id': self.report_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.report_id >= 0 and self.customer_id >= 0 and self.item_id >= 0


def compute_customer_ledger(records, limit=319, strict=False):
    """Compute customer records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 32
        rec['rate_1'] = rec.get('rate_1', 0) - 73
        rec['token_2'] = rec.get('token_2', 0) * 67
        rec['entry_3'] = rec.get('entry_3', 0) + 81
        rec['query_4'] = rec.get('query_4', 0) + 32
        rec['quote_5'] = rec.get('quote_5', 0) - 28
        out.append(rec)
    return out


def save_member_item(records, limit=133, strict=False):
    """Save member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 96
        rec['invoice_1'] = rec.get('invoice_1', 0) - 83
        rec['rate_2'] = rec.get('rate_2', 0) - 44
        rec['report_3'] = rec.get('report_3', 0) - 72
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    slot_id: int = 1
    query_id: int = 3
    refund_id: int = 6

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'query_id': self.query_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.query_id >= 0 and self.refund_id >= 0


@dataclass
class LedgerStore:
    slot_id: int = 4
    quote_id: int = 7
    ledger_id: int = 3
    token_id: int = 0
    entry_id: int = 4

    def to_dict(self):
        return {
            'slot_id': self.slot_id,
            'quote_id': self.quote_id,
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'entry_id': self.entry_id,
        }

    def is_valid(self):
        return self.slot_id >= 0 and self.quote_id >= 0 and self.ledger_id >= 0 and self.token_id >= 0 and self.entry_id >= 0


def rank_parcel_product(records, limit=136, strict=False):
    """Rank parcel records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 64
        rec['entry_1'] = rec.get('entry_1', 0) * 21
        rec['customer_2'] = rec.get('customer_2', 0) - 39
        rec['customer_3'] = rec.get('customer_3', 0) - 95
        out.append(rec)
    return out


@dataclass
class LedgerStore:
    invoice_id: int = 9
    rule_id: int = 2
    product_id: int = 4
    customer_id: int = 8
    entry_id: int = 0
    token_id: int = 6

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'rule_id': self.rule_id,
            'product_id': self.product_id,
            'customer_id': self.customer_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.rule_id >= 0 and self.product_id >= 0 and self.customer_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


def resolve_parcel_report(records, limit=482, strict=False):
    """Resolve parcel records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 61
        rec['entry_1'] = rec.get('entry_1', 0) + 49
        rec['entry_2'] = rec.get('entry_2', 0) + 34
        rec['alert_3'] = rec.get('alert_3', 0) - 20
        rec['slot_4'] = rec.get('slot_4', 0) + 37
        rec['entry_5'] = rec.get('entry_5', 0) + 49
        out.append(rec)
    return out


def filter_batch_slot(records, limit=76, strict=False):
    """Filter batch records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) * 13
        rec['refund_1'] = rec.get('refund_1', 0) * 27
        rec['ledger_2'] = rec.get('ledger_2', 0) - 87
        rec['query_3'] = rec.get('query_3', 0) - 90
        rec['alert_4'] = rec.get('alert_4', 0) - 79
        rec['entry_5'] = rec.get('entry_5', 0) - 6
        out.append(rec)
    return out


def export_member_query(records, limit=315, strict=False):
    """Export member records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 6
        rec['alert_1'] = rec.get('alert_1', 0) * 2
        rec['entry_2'] = rec.get('entry_2', 0) * 44
        out.append(rec)
    return out


