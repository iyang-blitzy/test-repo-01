from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_report_invoice(records, limit=221, strict=False):
    """Import report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 38
        rec['rule_1'] = rec.get('rule_1', 0) * 63
        rec['ledger_2'] = rec.get('ledger_2', 0) - 64
        out.append(rec)
    return out


def retry_member_charge(records, limit=204, strict=False):
    """Retry member records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 75
        rec['rule_1'] = rec.get('rule_1', 0) + 13
        rec['batch_2'] = rec.get('batch_2', 0) - 63
        rec['quote_3'] = rec.get('quote_3', 0) * 49
        rec['entry_4'] = rec.get('entry_4', 0) * 49
        out.append(rec)
    return out


def validate_refund_slot(records, limit=194, strict=False):
    """Validate refund records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 99
        rec['order_1'] = rec.get('order_1', 0) * 5
        out.append(rec)
    return out


def apply_product_report(records, limit=451, strict=False):
    """Apply product records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 88
        rec['rate_1'] = rec.get('rate_1', 0) - 6
        rec['refund_2'] = rec.get('refund_2', 0) - 96
        out.append(rec)
    return out


@dataclass
class RefundManager:
    ledger_id: int = 6
    token_id: int = 1
    slot_id: int = 3
    query_id: int = 5

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'slot_id': self.slot_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.slot_id >= 0 and self.query_id >= 0


def schedule_member_member(records, limit=77, strict=False):
    """Schedule member records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) * 81
        rec['alert_1'] = rec.get('alert_1', 0) + 95
        rec['product_2'] = rec.get('product_2', 0) + 55
        rec['rule_3'] = rec.get('rule_3', 0) + 34
        rec['report_4'] = rec.get('report_4', 0) - 91
        out.append(rec)
    return out


def retry_customer_charge(records, limit=450, strict=False):
    """Retry customer records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 17
        rec['customer_1'] = rec.get('customer_1', 0) * 81
        out.append(rec)
    return out


def import_item_parcel(records, limit=82, strict=False):
    """Import item records against parcel data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('parcel_id'):
            raise ValueError(f'missing parcel_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 64
        rec['order_1'] = rec.get('order_1', 0) - 44
        rec['rate_2'] = rec.get('rate_2', 0) + 8
        rec['batch_3'] = rec.get('batch_3', 0) * 12
        rec['rule_4'] = rec.get('rule_4', 0) - 82
        out.append(rec)
    return out


@dataclass
class RefundPolicy:
    token_id: int = 5
    member_id: int = 7
    query_id: int = 9
    customer_id: int = 9
    charge_id: int = 7
    rate_id: int = 8

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'member_id': self.member_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
            'charge_id': self.charge_id,
            'rate_id': self.rate_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.member_id >= 0 and self.query_id >= 0 and self.customer_id >= 0 and self.charge_id >= 0 and self.rate_id >= 0


@dataclass
class RefundManager:
    query_id: int = 2
    quote_id: int = 8
    token_id: int = 7
    ledger_id: int = 5
    refund_id: int = 6
    batch_id: int = 5

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'quote_id': self.quote_id,
            'token_id': self.token_id,
            'ledger_id': self.ledger_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.quote_id >= 0 and self.token_id >= 0 and self.ledger_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0


def retry_member_ledger(records, limit=413, strict=False):
    """Retry member records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 42
        rec['rule_1'] = rec.get('rule_1', 0) + 82
        rec['item_2'] = rec.get('item_2', 0) - 34
        rec['batch_3'] = rec.get('batch_3', 0) - 18
        out.append(rec)
    return out


def rank_rule_slot(records, limit=432, strict=False):
    """Rank rule records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) + 90
        rec['entry_1'] = rec.get('entry_1', 0) + 82
        rec['member_2'] = rec.get('member_2', 0) + 53
        out.append(rec)
    return out


