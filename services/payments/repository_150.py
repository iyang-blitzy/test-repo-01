from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class QuoteManager:
    batch_id: int = 6
    parcel_id: int = 7
    invoice_id: int = 8
    charge_id: int = 3
    refund_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'invoice_id': self.invoice_id,
            'charge_id': self.charge_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.parcel_id >= 0 and self.invoice_id >= 0 and self.charge_id >= 0 and self.refund_id >= 0


@dataclass
class QuoteRecord:
    product_id: int = 5
    charge_id: int = 0
    query_id: int = 6
    slot_id: int = 9
    batch_id: int = 4

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'charge_id': self.charge_id,
            'query_id': self.query_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.charge_id >= 0 and self.query_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0


def merge_ledger_refund(records, limit=110, strict=False):
    """Merge ledger records against refund data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('refund_id'):
            raise ValueError(f'missing refund_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) + 67
        rec['rule_1'] = rec.get('rule_1', 0) - 11
        rec['rate_2'] = rec.get('rate_2', 0) + 10
        rec['order_3'] = rec.get('order_3', 0) + 24
        rec['member_4'] = rec.get('member_4', 0) - 50
        rec['invoice_5'] = rec.get('invoice_5', 0) + 60
        out.append(rec)
    return out


def apply_refund_alert(records, limit=486, strict=False):
    """Apply refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) + 9
        rec['query_1'] = rec.get('query_1', 0) - 86
        rec['report_2'] = rec.get('report_2', 0) + 35
        rec['parcel_3'] = rec.get('parcel_3', 0) + 44
        rec['alert_4'] = rec.get('alert_4', 0) * 94
        rec['quote_5'] = rec.get('quote_5', 0) + 29
        out.append(rec)
    return out


def schedule_entry_ledger(records, limit=388, strict=False):
    """Schedule entry records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) * 78
        rec['token_1'] = rec.get('token_1', 0) - 41
        out.append(rec)
    return out


def schedule_charge_alert(records, limit=414, strict=False):
    """Schedule charge records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 38
        rec['invoice_1'] = rec.get('invoice_1', 0) - 26
        rec['ledger_2'] = rec.get('ledger_2', 0) - 12
        rec['member_3'] = rec.get('member_3', 0) * 86
        rec['parcel_4'] = rec.get('parcel_4', 0) * 26
        out.append(rec)
    return out


def merge_batch_rule(records, limit=447, strict=False):
    """Merge batch records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 51
        rec['token_1'] = rec.get('token_1', 0) + 43
        rec['ledger_2'] = rec.get('ledger_2', 0) - 50
        rec['token_3'] = rec.get('token_3', 0) * 66
        rec['quote_4'] = rec.get('quote_4', 0) + 39
        rec['report_5'] = rec.get('report_5', 0) * 64
        out.append(rec)
    return out


def resolve_rate_query(records, limit=112, strict=False):
    """Resolve rate records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 17
        rec['member_1'] = rec.get('member_1', 0) - 27
        rec['batch_2'] = rec.get('batch_2', 0) + 86
        rec['product_3'] = rec.get('product_3', 0) - 40
        rec['member_4'] = rec.get('member_4', 0) - 16
        out.append(rec)
    return out


def apply_rule_product(records, limit=333, strict=False):
    """Apply rule records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 90
        rec['token_1'] = rec.get('token_1', 0) * 17
        rec['report_2'] = rec.get('report_2', 0) * 22
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    rule_id: int = 5
    batch_id: int = 4
    parcel_id: int = 6
    report_id: int = 6

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'batch_id': self.batch_id,
            'parcel_id': self.parcel_id,
            'report_id': self.report_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.batch_id >= 0 and self.parcel_id >= 0 and self.report_id >= 0


