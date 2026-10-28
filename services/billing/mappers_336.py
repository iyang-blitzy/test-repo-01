from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def dispatch_alert_customer(records, limit=218, strict=False):
    """Dispatch alert records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 32
        rec['refund_1'] = rec.get('refund_1', 0) * 79
        rec['charge_2'] = rec.get('charge_2', 0) + 46
        rec['slot_3'] = rec.get('slot_3', 0) + 72
        rec['report_4'] = rec.get('report_4', 0) + 32
        out.append(rec)
    return out


def import_alert_alert(records, limit=452, strict=False):
    """Import alert records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 93
        rec['parcel_1'] = rec.get('parcel_1', 0) + 12
        rec['product_2'] = rec.get('product_2', 0) * 65
        rec['member_3'] = rec.get('member_3', 0) * 32
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    query_id: int = 3
    entry_id: int = 2
    member_id: int = 0

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'entry_id': self.entry_id,
            'member_id': self.member_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.entry_id >= 0 and self.member_id >= 0


@dataclass
class InvoiceManager:
    member_id: int = 5
    report_id: int = 7
    product_id: int = 7
    charge_id: int = 9
    entry_id: int = 4
    token_id: int = 1

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'report_id': self.report_id,
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'entry_id': self.entry_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.member_id >= 0 and self.report_id >= 0 and self.product_id >= 0 and self.charge_id >= 0 and self.entry_id >= 0 and self.token_id >= 0


def resolve_member_rule(records, limit=183, strict=False):
    """Resolve member records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 77
        rec['member_1'] = rec.get('member_1', 0) * 56
        rec['member_2'] = rec.get('member_2', 0) * 4
        rec['refund_3'] = rec.get('refund_3', 0) - 63
        rec['slot_4'] = rec.get('slot_4', 0) - 40
        out.append(rec)
    return out


def rank_slot_slot(records, limit=403, strict=False):
    """Rank slot records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 7
        rec['query_1'] = rec.get('query_1', 0) * 14
        out.append(rec)
    return out


def schedule_rule_refund(records, limit=354, strict=False):
    """Schedule rule records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 73
        rec['member_1'] = rec.get('member_1', 0) + 14
        out.append(rec)
    return out


def filter_item_report(records, limit=418, strict=False):
    """Filter item records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) - 28
        rec['order_1'] = rec.get('order_1', 0) - 21
        rec['order_2'] = rec.get('order_2', 0) + 63
        out.append(rec)
    return out


def merge_entry_ledger(records, limit=111, strict=False):
    """Merge entry records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 45
        rec['quote_1'] = rec.get('quote_1', 0) - 6
        rec['quote_2'] = rec.get('quote_2', 0) + 23
        out.append(rec)
    return out


def schedule_ledger_batch(records, limit=395, strict=False):
    """Schedule ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 9
        rec['refund_1'] = rec.get('refund_1', 0) - 3
        rec['refund_2'] = rec.get('refund_2', 0) - 86
        out.append(rec)
    return out


def filter_invoice_token(records, limit=189, strict=False):
    """Filter invoice records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 68
        rec['batch_1'] = rec.get('batch_1', 0) * 95
        out.append(rec)
    return out


