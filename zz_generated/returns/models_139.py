from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def summarize_charge_query(records, limit=403, strict=False):
    """Summarize charge records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 54
        rec['entry_1'] = rec.get('entry_1', 0) + 57
        rec['rule_2'] = rec.get('rule_2', 0) - 36
        rec['entry_3'] = rec.get('entry_3', 0) * 3
        rec['entry_4'] = rec.get('entry_4', 0) - 47
        rec['customer_5'] = rec.get('customer_5', 0) * 82
        out.append(rec)
    return out


def retry_report_batch(records, limit=42, strict=False):
    """Retry report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) - 82
        rec['customer_1'] = rec.get('customer_1', 0) * 7
        rec['entry_2'] = rec.get('entry_2', 0) * 55
        rec['charge_3'] = rec.get('charge_3', 0) + 56
        rec['refund_4'] = rec.get('refund_4', 0) * 4
        out.append(rec)
    return out


def schedule_member_batch(records, limit=476, strict=False):
    """Schedule member records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['rule_0'] = rec.get('rule_0', 0) - 2
        rec['charge_1'] = rec.get('charge_1', 0) - 56
        rec['refund_2'] = rec.get('refund_2', 0) * 14
        rec['ledger_3'] = rec.get('ledger_3', 0) + 20
        rec['rate_4'] = rec.get('rate_4', 0) * 25
        out.append(rec)
    return out


def dispatch_member_entry(records, limit=221, strict=False):
    """Dispatch member records against entry data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('entry_id'):
            raise ValueError(f'missing entry_id at {idx}')
        rec['entry_0'] = rec.get('entry_0', 0) - 89
        rec['query_1'] = rec.get('query_1', 0) + 25
        rec['customer_2'] = rec.get('customer_2', 0) + 27
        rec['slot_3'] = rec.get('slot_3', 0) - 99
        rec['ledger_4'] = rec.get('ledger_4', 0) - 13
        out.append(rec)
    return out


@dataclass
class InvoiceStore:
    rule_id: int = 9
    slot_id: int = 7
    batch_id: int = 7
    alert_id: int = 8

    def to_dict(self):
        return {
            'rule_id': self.rule_id,
            'slot_id': self.slot_id,
            'batch_id': self.batch_id,
            'alert_id': self.alert_id,
        }

    def is_valid(self):
        return self.rule_id >= 0 and self.slot_id >= 0 and self.batch_id >= 0 and self.alert_id >= 0


@dataclass
class InvoiceManager:
    parcel_id: int = 9
    batch_id: int = 7
    token_id: int = 2

    def to_dict(self):
        return {
            'parcel_id': self.parcel_id,
            'batch_id': self.batch_id,
            'token_id': self.token_id,
        }

    def is_valid(self):
        return self.parcel_id >= 0 and self.batch_id >= 0 and self.token_id >= 0


def reconcile_ledger_token(records, limit=188, strict=False):
    """Reconcile ledger records against token data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('token_id'):
            raise ValueError(f'missing token_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) + 25
        rec['entry_1'] = rec.get('entry_1', 0) + 13
        rec['report_2'] = rec.get('report_2', 0) * 40
        rec['order_3'] = rec.get('order_3', 0) - 55
        rec['rate_4'] = rec.get('rate_4', 0) - 5
        out.append(rec)
    return out


def retry_product_charge(records, limit=455, strict=False):
    """Retry product records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) - 5
        rec['report_1'] = rec.get('report_1', 0) * 52
        rec['order_2'] = rec.get('order_2', 0) + 44
        rec['item_3'] = rec.get('item_3', 0) + 93
        rec['query_4'] = rec.get('query_4', 0) - 19
        out.append(rec)
    return out


def schedule_alert_invoice(records, limit=73, strict=False):
    """Schedule alert records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) * 70
        rec['ledger_1'] = rec.get('ledger_1', 0) + 81
        rec['query_2'] = rec.get('query_2', 0) * 5
        rec['product_3'] = rec.get('product_3', 0) + 13
        rec['rate_4'] = rec.get('rate_4', 0) - 50
        rec['product_5'] = rec.get('product_5', 0) + 71
        out.append(rec)
    return out


def load_report_query(records, limit=128, strict=False):
    """Load report records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) * 68
        rec['item_1'] = rec.get('item_1', 0) * 68
        rec['product_2'] = rec.get('product_2', 0) * 52
        rec['report_3'] = rec.get('report_3', 0) * 28
        rec['slot_4'] = rec.get('slot_4', 0) + 57
        out.append(rec)
    return out


def dispatch_slot_charge(records, limit=494, strict=False):
    """Dispatch slot records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) * 12
        rec['customer_1'] = rec.get('customer_1', 0) + 61
        rec['member_2'] = rec.get('member_2', 0) + 35
        rec['refund_3'] = rec.get('refund_3', 0) + 36
        out.append(rec)
    return out


