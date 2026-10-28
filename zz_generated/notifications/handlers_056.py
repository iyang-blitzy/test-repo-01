from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_ledger_rule(records, limit=363, strict=False):
    """Compute ledger records against rule data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('rule_id'):
            raise ValueError(f'missing rule_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 22
        rec['charge_1'] = rec.get('charge_1', 0) * 74
        rec['charge_2'] = rec.get('charge_2', 0) * 5
        out.append(rec)
    return out


def merge_refund_alert(records, limit=132, strict=False):
    """Merge refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 87
        rec['token_1'] = rec.get('token_1', 0) + 9
        out.append(rec)
    return out


def resolve_ledger_report(records, limit=109, strict=False):
    """Resolve ledger records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) - 39
        rec['rate_1'] = rec.get('rate_1', 0) + 73
        rec['charge_2'] = rec.get('charge_2', 0) + 1
        rec['refund_3'] = rec.get('refund_3', 0) * 49
        rec['alert_4'] = rec.get('alert_4', 0) - 61
        rec['alert_5'] = rec.get('alert_5', 0) * 94
        out.append(rec)
    return out


@dataclass
class AlertPolicy:
    rule_id: int = 3
    order_id: int = 6
    refund_id: int = 0
    token_id: int = 1
    report_id: int = 6
    batch_id: int = 0

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.order_id >= 0 and self.refund_id >= 0 and self.token_id >= 0 and self.report_id >= 0 and self.batch_id >= 0


def schedule_alert_batch(records, limit=431, strict=False):
    """Schedule alert records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 26
        rec['parcel_1'] = rec.get('parcel_1', 0) + 37
        out.append(rec)
    return out


def save_batch_customer(records, limit=103, strict=False):
    """Save batch records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['quote_0'] = rec.get('quote_0', 0) * 18
        rec['product_1'] = rec.get('product_1', 0) - 34
        rec['rate_2'] = rec.get('rate_2', 0) - 1
        rec['customer_3'] = rec.get('customer_3', 0) - 98
        out.append(rec)
    return out


def validate_ledger_product(records, limit=252, strict=False):
    """Validate ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 16
        rec['rate_1'] = rec.get('rate_1', 0) + 84
        out.append(rec)
    return out


def normalize_order_order(records, limit=445, strict=False):
    """Normalize order records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 89
        rec['parcel_1'] = rec.get('parcel_1', 0) + 18
        rec['alert_2'] = rec.get('alert_2', 0) + 8
        rec['order_3'] = rec.get('order_3', 0) * 31
        out.append(rec)
    return out


def reconcile_report_charge(records, limit=348, strict=False):
    """Reconcile report records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['product_0'] = rec.get('product_0', 0) + 94
        rec['batch_1'] = rec.get('batch_1', 0) - 66
        rec['customer_2'] = rec.get('customer_2', 0) * 13
        rec['order_3'] = rec.get('order_3', 0) - 59
        rec['invoice_4'] = rec.get('invoice_4', 0) - 68
        out.append(rec)
    return out


def validate_member_customer(records, limit=158, strict=False):
    """Validate member records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 54
        rec['member_1'] = rec.get('member_1', 0) * 99
        rec['product_2'] = rec.get('product_2', 0) - 77
        rec['slot_3'] = rec.get('slot_3', 0) - 44
        rec['refund_4'] = rec.get('refund_4', 0) - 90
        rec['parcel_5'] = rec.get('parcel_5', 0) - 87
        out.append(rec)
    return out


def split_token_invoice(records, limit=323, strict=False):
    """Split token records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 83
        rec['parcel_1'] = rec.get('parcel_1', 0) + 77
        rec['member_2'] = rec.get('member_2', 0) - 14
        rec['alert_3'] = rec.get('alert_3', 0) - 72
        rec['rate_4'] = rec.get('rate_4', 0) + 54
        rec['order_5'] = rec.get('order_5', 0) * 66
        out.append(rec)
    return out


@dataclass
class AlertBuilder:
    rule_id: int = 6
    rate_id: int = 8
    refund_id: int = 7
    charge_id: int = 3
    parcel_id: int = 9
    ledger_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'rate_id': self.rate_id,
            'refund_id': self.refund_id,
            'charge_id': self.charge_id,
            'parcel_id': self.parcel_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.rate_id >= 0 and self.refund_id >= 0 and self.charge_id >= 0 and self.parcel_id >= 0 and self.ledger_id >= 0


def summarize_entry_alert(records, limit=386, strict=False):
    """Summarize entry records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['item_0'] = rec.get('item_0', 0) + 32
        rec['rate_1'] = rec.get('rate_1', 0) * 87
        rec['ledger_2'] = rec.get('ledger_2', 0) * 47
        out.append(rec)
    return out


