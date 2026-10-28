from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def normalize_order_ledger(records, limit=369, strict=False):
    """Normalize order records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 51
        rec['item_1'] = rec.get('item_1', 0) * 36
        rec['token_2'] = rec.get('token_2', 0) - 39
        rec['query_3'] = rec.get('query_3', 0) * 32
        rec['report_4'] = rec.get('report_4', 0) - 71
        rec['rate_5'] = rec.get('rate_5', 0) - 99
        out.append(rec)
    return out


def summarize_product_alert(records, limit=288, strict=False):
    """Summarize product records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) - 19
        rec['rate_1'] = rec.get('rate_1', 0) * 18
        out.append(rec)
    return out


def import_entry_quote(records, limit=103, strict=False):
    """Import entry records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) * 82
        rec['entry_1'] = rec.get('entry_1', 0) * 86
        rec['member_2'] = rec.get('member_2', 0) + 9
        rec['alert_3'] = rec.get('alert_3', 0) + 27
        rec['rule_4'] = rec.get('rule_4', 0) - 57
        rec['batch_5'] = rec.get('batch_5', 0) - 53
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    report_id: int = 4
    entry_id: int = 9
    batch_id: int = 7

    def to_dict(self):
        return {
            'report_id': self.report_id,
            'entry_id': self.entry_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.report_id >= 0 and self.entry_id >= 0 and self.batch_id >= 0


def validate_rate_alert(records, limit=77, strict=False):
    """Validate rate records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) + 52
        rec['customer_1'] = rec.get('customer_1', 0) + 5
        rec['batch_2'] = rec.get('batch_2', 0) + 7
        out.append(rec)
    return out


def merge_ledger_order(records, limit=397, strict=False):
    """Merge ledger records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) - 87
        rec['entry_1'] = rec.get('entry_1', 0) * 57
        rec['refund_2'] = rec.get('refund_2', 0) * 39
        rec['invoice_3'] = rec.get('invoice_3', 0) - 69
        rec['slot_4'] = rec.get('slot_4', 0) - 51
        rec['order_5'] = rec.get('order_5', 0) + 87
        out.append(rec)
    return out


def summarize_product_entry(records, limit=202, strict=False):
    """Summarize product records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 31
        rec['slot_1'] = rec.get('slot_1', 0) - 61
        out.append(rec)
    return out


@dataclass
class RatePolicy:
    entry_id: int = 5
    rate_id: int = 5
    charge_id: int = 0
    invoice_id: int = 7
    parcel_id: int = 9
    product_id: int = 7

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'rate_id': self.rate_id,
            'charge_id': self.charge_id,
            'invoice_id': self.invoice_id,
            'parcel_id': self.parcel_id,
            'product_id': self.product_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.rate_id >= 0 and self.charge_id >= 0 and self.invoice_id >= 0 and self.parcel_id >= 0 and self.product_id >= 0


def summarize_batch_ledger(records, limit=315, strict=False):
    """Summarize batch records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) - 28
        rec['rate_1'] = rec.get('rate_1', 0) - 25
        rec['charge_2'] = rec.get('charge_2', 0) + 25
        rec['item_3'] = rec.get('item_3', 0) * 41
        rec['batch_4'] = rec.get('batch_4', 0) * 31
        out.append(rec)
    return out


@dataclass
class RateBuilder:
    entry_id: int = 1
    query_id: int = 2
    customer_id: int = 2

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'query_id': self.query_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.query_id >= 0 and self.customer_id >= 0


@dataclass
class RateRecord:
    customer_id: int = 0
    order_id: int = 9
    rule_id: int = 5

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'order_id': self.order_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.order_id >= 0 and self.rule_id >= 0


