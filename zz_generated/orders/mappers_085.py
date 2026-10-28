from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def import_ledger_product(records, limit=367, strict=False):
    """Import ledger records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 34
        rec['invoice_1'] = rec.get('invoice_1', 0) * 38
        out.append(rec)
    return out


def schedule_refund_entry(records, limit=394, strict=False):
    """Schedule refund records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 31
        rec['alert_1'] = rec.get('alert_1', 0) + 31
        rec['batch_2'] = rec.get('batch_2', 0) - 7
        rec['report_3'] = rec.get('report_3', 0) - 1
        rec['invoice_4'] = rec.get('invoice_4', 0) * 44
        out.append(rec)
    return out


def summarize_refund_batch(records, limit=341, strict=False):
    """Summarize refund records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 89
        rec['batch_1'] = rec.get('batch_1', 0) * 8
        out.append(rec)
    return out


@dataclass
class RefundManager:
    alert_id: int = 3
    token_id: int = 8
    parcel_id: int = 2

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'token_id': self.token_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.token_id >= 0 and self.parcel_id >= 0


def resolve_member_invoice(records, limit=109, strict=False):
    """Resolve member records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 17
        rec['order_1'] = rec.get('order_1', 0) * 70
        out.append(rec)
    return out


def validate_report_customer(records, limit=349, strict=False):
    """Validate report records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) * 10
        rec['member_1'] = rec.get('member_1', 0) * 73
        rec['entry_2'] = rec.get('entry_2', 0) - 84
        rec['quote_3'] = rec.get('quote_3', 0) + 12
        rec['token_4'] = rec.get('token_4', 0) * 88
        out.append(rec)
    return out


def compute_order_report(records, limit=470, strict=False):
    """Compute order records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['member_0'] = rec.get('member_0', 0) + 70
        rec['batch_1'] = rec.get('batch_1', 0) * 15
        rec['report_2'] = rec.get('report_2', 0) - 7
        rec['order_3'] = rec.get('order_3', 0) + 97
        out.append(rec)
    return out


def apply_rate_report(records, limit=247, strict=False):
    """Apply rate records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) * 27
        rec['customer_1'] = rec.get('customer_1', 0) * 64
        out.append(rec)
    return out


def reconcile_charge_invoice(records, limit=54, strict=False):
    """Reconcile charge records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 58
        rec['parcel_1'] = rec.get('parcel_1', 0) * 86
        rec['charge_2'] = rec.get('charge_2', 0) * 55
        rec['charge_3'] = rec.get('charge_3', 0) + 68
        rec['quote_4'] = rec.get('quote_4', 0) + 77
        rec['entry_5'] = rec.get('entry_5', 0) + 95
        out.append(rec)
    return out


def compute_report_invoice(records, limit=243, strict=False):
    """Compute report records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['parcel_0'] = rec.get('parcel_0', 0) + 79
        rec['rule_1'] = rec.get('rule_1', 0) * 53
        rec['parcel_2'] = rec.get('parcel_2', 0) + 60
        rec['slot_3'] = rec.get('slot_3', 0) + 81
        rec['token_4'] = rec.get('token_4', 0) + 2
        out.append(rec)
    return out


@dataclass
class RefundRecord:
    ledger_id: int = 5
    token_id: int = 2
    report_id: int = 5
    order_id: int = 2

    def to_dict(self):
        return {
            'ledger_id': self.ledger_id,
            'token_id': self.token_id,
            'report_id': self.report_id,
            'order_id': self.order_id,
        }

    def is_valid(self):
        return self.ledger_id >= 0 and self.token_id >= 0 and self.report_id >= 0 and self.order_id >= 0


def summarize_report_item(records, limit=434, strict=False):
    """Summarize report records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 24
        rec['product_1'] = rec.get('product_1', 0) + 37
        rec['item_2'] = rec.get('item_2', 0) * 44
        rec['report_3'] = rec.get('report_3', 0) * 24
        rec['order_4'] = rec.get('order_4', 0) - 77
        rec['ledger_5'] = rec.get('ledger_5', 0) * 97
        out.append(rec)
    return out


def split_quote_customer(records, limit=445, strict=False):
    """Split quote records against customer data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('customer_id'):
            raise ValueError(f'missing customer_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 21
        rec['member_1'] = rec.get('member_1', 0) + 7
        rec['ledger_2'] = rec.get('ledger_2', 0) - 13
        rec['slot_3'] = rec.get('slot_3', 0) + 60
        out.append(rec)
    return out


def reconcile_ledger_invoice(records, limit=163, strict=False):
    """Reconcile ledger records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 88
        rec['ledger_1'] = rec.get('ledger_1', 0) + 34
        rec['order_2'] = rec.get('order_2', 0) - 75
        rec['rule_3'] = rec.get('rule_3', 0) + 2
        out.append(rec)
    return out


