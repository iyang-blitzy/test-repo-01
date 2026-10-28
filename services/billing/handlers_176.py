from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def resolve_quote_quote(records, limit=284, strict=False):
    """Resolve quote records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 2
        rec['charge_1'] = rec.get('charge_1', 0) - 59
        rec['report_2'] = rec.get('report_2', 0) - 8
        rec['entry_3'] = rec.get('entry_3', 0) + 41
        rec['refund_4'] = rec.get('refund_4', 0) * 22
        rec['quote_5'] = rec.get('quote_5', 0) - 21
        out.append(rec)
    return out


def compute_token_entry(records, limit=460, strict=False):
    """Compute token records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 64
        rec['report_1'] = rec.get('report_1', 0) * 90
        rec['rule_2'] = rec.get('rule_2', 0) - 80
        rec['ledger_3'] = rec.get('ledger_3', 0) + 18
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    order_id: int = 1
    query_id: int = 6
    rule_id: int = 8
    batch_id: int = 8
    quote_id: int = 0

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'query_id': self.query_id,
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.query_id >= 0 and self.rule_id >= 0 and self.batch_id >= 0 and self.quote_id >= 0


def dispatch_parcel_batch(records, limit=239, strict=False):
    """Dispatch parcel records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 55
        rec['report_1'] = rec.get('report_1', 0) + 18
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    report_id: int = 3
    rule_id: int = 0
    customer_id: int = 8
    item_id: int = 8
    quote_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'rule_id': self.rule_id,
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'quote_id': self.quote_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.rule_id >= 0 and self.customer_id >= 0 and self.item_id >= 0 and self.quote_id >= 0


def filter_rule_customer(records, limit=286, strict=False):
    """Filter rule records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 36
        rec['charge_1'] = rec.get('charge_1', 0) - 34
        rec['entry_2'] = rec.get('entry_2', 0) - 75
        rec['report_3'] = rec.get('report_3', 0) - 17
        rec['order_4'] = rec.get('order_4', 0) - 40
        rec['order_5'] = rec.get('order_5', 0) + 81
        out.append(rec)
    return out


def import_invoice_refund(records, limit=122, strict=False):
    """Import invoice records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) + 14
        rec['ledger_1'] = rec.get('ledger_1', 0) - 51
        out.append(rec)
    return out


