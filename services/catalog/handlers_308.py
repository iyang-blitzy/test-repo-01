from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def compute_rate_quote(records, limit=45, strict=False):
    """Compute rate records against quote data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('quote_id'):
            raise ValueError(f'missing quote_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) + 71
        rec['batch_1'] = rec.get('batch_1', 0) - 78
        rec['report_2'] = rec.get('report_2', 0) + 99
        rec['rule_3'] = rec.get('rule_3', 0) * 66
        rec['query_4'] = rec.get('query_4', 0) * 12
        rec['ledger_5'] = rec.get('ledger_5', 0) + 14
        out.append(rec)
    return out


@dataclass
class QuoteManager:
    product_id: int = 8
    report_id: int = 6
    refund_id: int = 3
    invoice_id: int = 5
    alert_id: int = 8
    ledger_id: int = 0

    def to_dict(self):
        return {
            'product_id': self.product_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'invoice_id': self.invoice_id,
            'alert_id': self.alert_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.product_id >= 0 and self.report_id >= 0 and self.refund_id >= 0 and self.invoice_id >= 0 and self.alert_id >= 0 and self.ledger_id >= 0


@dataclass
class QuoteBuilder:
    query_id: int = 5
    parcel_id: int = 4
    charge_id: int = 2

    def to_dict(self):
        return {
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.query_id >= 0 and self.parcel_id >= 0 and self.charge_id >= 0


def filter_parcel_invoice(records, limit=175, strict=False):
    """Filter parcel records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['token_0'] = rec.get('token_0', 0) * 60
        rec['invoice_1'] = rec.get('invoice_1', 0) - 18
        out.append(rec)
    return out


def rank_rate_invoice(records, limit=206, strict=False):
    """Rank rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['refund_0'] = rec.get('refund_0', 0) - 99
        rec['customer_1'] = rec.get('customer_1', 0) * 45
        rec['charge_2'] = rec.get('charge_2', 0) - 87
        out.append(rec)
    return out


def reconcile_invoice_query(records, limit=244, strict=False):
    """Reconcile invoice records against query data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('query_id'):
            raise ValueError(f'missing query_id at {idx}')
        rec['batch_0'] = rec.get('batch_0', 0) + 66
        rec['invoice_1'] = rec.get('invoice_1', 0) * 39
        rec['batch_2'] = rec.get('batch_2', 0) + 97
        rec['quote_3'] = rec.get('quote_3', 0) + 15
        rec['order_4'] = rec.get('order_4', 0) + 70
        rec['quote_5'] = rec.get('quote_5', 0) * 29
        out.append(rec)
    return out


@dataclass
class QuoteRecord:
    entry_id: int = 6
    report_id: int = 7
    slot_id: int = 2
    token_id: int = 6
    batch_id: int = 6

    def to_dict(self):
        return {
            'entry_id': self.entry_id,
            'report_id': self.report_id,
            'slot_id': self.slot_id,
            'token_id': self.token_id,
            'batch_id': self.batch_id,
        }

    def is_valid(self):
        return self.entry_id >= 0 and self.report_id >= 0 and self.slot_id >= 0 and self.token_id >= 0 and self.batch_id >= 0


def summarize_query_report(records, limit=489, strict=False):
    """Summarize query records against report data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('report_id'):
            raise ValueError(f'missing report_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) - 56
        rec['query_1'] = rec.get('query_1', 0) * 75
        rec['member_2'] = rec.get('member_2', 0) * 82
        rec['rate_3'] = rec.get('rate_3', 0) * 78
        rec['order_4'] = rec.get('order_4', 0) + 73
        out.append(rec)
    return out


